# Author: Jared Contant
# Since: 2026-05-10
# Description: Contains functions related to sending emails when tour times are assgined.

from tour_guide import TourGuide
from tour_time import TourTime

from appscript import app, k
from mactypes import Alias

from settings import TO_TIME_SUBJECT, TO_GUIDE_SUBJECT, CC_FIELD_EMAILS, SATURDAY_SUBJECT, BALK_SUBJECT
from settings import get_to_guide_body, get_to_time_body, get_to_saturday_time_body, get_to_guide_saturday_only_body, get_to_guide_balked_assign


class Outlook:
    def __init__(self) -> None:
        self.client = app('Microsoft Outlook')


class Message:
    """A class that represents a single email message with various embedded functions.
    """
    def __init__(self, subject='', body='', to_recip=[], cc_recip=[], 
                 send_now=False, show_now=False, parent=None) -> None:
        """Creates a new message object with the specified presets and may perform instant send 
        or show actions if desired.

        Args:
            subject (str, optional): The email's subject. Defaults to ''.
            body (str, optional): The message body. Defaults to ''.
            to_recip (list, optional): All recipients in the to field. Defaults to [].
            cc_recip (list, optional): All recipients in the cc field. Defaults to [].
            send_now (bool, optional): Whether the message should send instantly after creation. 
            Defaults to False.
            show_now (bool, optional): Whether the message should display as an Outlook window on
            the screen after creation. Defaults to False.
            parent (appscript.app, optional): The app client to use when creating the email. 
            Defaults to None, which will implictly select Outlook. Clients should be from 
            appscript.app().
        """
        if parent is None:
            parent = Outlook()
        client = parent.client
        
        self.msg = client.make(
            new=k.outgoing_message, 
            with_properties={k.subject: subject, k.content: body})
        self.sent = False
        
        self.add_recipients(to_recip, "to")
        self.add_recipients(cc_recip, "cc")
        
        if send_now: 
            self.send()
            self.sent = True
        if show_now: self.show()
        
        
    def add_recipients(self, emails, recip_type="to") -> None:
        """Adds recipients to this email. Will place them in the field specified in the type 
        parameter as described below.
        NOTE: Not functional after the message is sent.

        Args:
            emails (str | list[str]): The email or emails 
            recip_type (str, optional): The recipient type to add allowed types are 'to', 'cc', and 
            'bcc'. All other types will raise an Exception. Defaults to "to".

        Raises:
            Exception: If the passed recipient type is unknown.
        """
        if self.sent: 
            raise RuntimeError("[ERROR] Cannot add a recipient to a message after it is sent!")
        if not isinstance(emails, list):
            emails = [emails]
        
        if recip_type == "to":
            recipient = k.to_recipient
        elif recip_type == "cc":
            recipient = k.cc_recipient
        elif recip_type == "bcc":
            recipient = k.bcc_recipient
        else:
            raise Exception(f"Passed unknown recipient type: {recip_type}")
        
        for email in emails:
            self.msg.make(new=recipient, with_properties={k.email_address: {k.address: email}})
    
    
    def add_attachment(self, path: str) -> None:
        """Adds an attachment to this message.
        NOTE: Not functional after the message is sent.

        Args:
            path (str): The path to the attachment.
        """
        if self.sent:
            raise RuntimeError("[ERROR] Cannot add an attachment after a message is sent!")
        p = Alias(path)
        self.msg.make(new=k.attachment, with_properties={k.file: p})
    
    
    def show(self) -> None:
        """Shows the message in an Outlook window on the screen. 
        NOTE: Not functional after the message is sent.
        """
        if self.sent:
            raise RuntimeError("[ERROR] Cannot show a message after it is sent!")
        self.msg.open()
        self.msg.activate()
    
    
    def send(self) -> None:
        """Instantly sends this message. Blocks future modification.
        """
        if self.sent:
            print(f"[WARN] Attempted to send message twice. Ignoring. Message object: {self.msg}")
            return
        self.msg.send()
        self.sent = True


class EmailBatch:
    """A class which holds a batch of Messages based on the passed TourGuide and TourTime objects.
    Has the capability to show and send the messages when generated.
    """
    def __init__(self, tour_times: list[TourTime], tour_guides: list[TourGuide], type: int,
                 saturday_times: list[TourTime]=[], balked_assign: list[TourGuide]=[], 
                 balked_saturday: list[TourGuide]=[], attachments: list[str]=[]) -> None:
        """Creates a new email batch to be sent to guides with varying messages and mode types. 
        The tour times and tour guides lists should contain all guides and times, as any 
        differences may create discreppancies in how the emails are rendered. The creation of one 
        batch does not show or send the messages, which must be accomplished via a separate method 
        call. There are five types for an email batch:
        
        Type 0: An email is sent to each tour guide which displays the tour times they have been
        assigned. No additional cc recipients are included. Only the assigned guide will get the 
        email.
        
        Type 1: An email is sent to each tour time, with each assigned guide placed in the "to" 
        recipient field and all specified cc recipients included.
        
        Type 2 (Saturday-only mode): An email is sent to each tour time, but individual emails
        are sent to each guide with their Saturday tour time.
        
        Type 3 (Saturday-only mode): An email is sent to each tour time, including Saturday tours.
        Thus, each guide receives one weekday tour time email and one Saturday tour time email.
        
        Type 4: (Saturday-only mode): The same as mode 0, but Saturday tours are included in the
        message.
        
        Any type not mentioned will raise an exception.

        Args:
            tour_times (list[TourTime]): All tour times used in the schedule.
            tour_guides (list[TourGuide]): All tour guides which were scheduled.
            type (int): The type in which to format the email batch (0-4).
            attachments (list[str]): Paths to attachments which should be added to all messages 
            in the batch. Defaults to [].
            saturday_times (list[TourTime]): All Saturday tour times for use when the 
            ENABLE_SATURDAY flag is set to True. Defaults to [].
            balked_assign (list[TourGuide]): A list of tour guides who were not assigned to the
            required number of tour times due to availability. Defualts to [].
            balked_saturday (list[TourGuide]): A list of tour guides who were not assigned
            to a Saturday tour time.

        Raises:
            Exception: If the mode does not exactly match 0-4.
        """
        self.tour_times = tour_times
        self.saturday_times = saturday_times
        self.tour_guides = tour_guides
        self.type = type
        self.balked_assign = balked_assign
        self.balked_assign_saturday = balked_saturday
        self.attachments = attachments
        self.__messages: list[Message] = []
        
        if self.type == 0:
            # All guides receive an email
            self.__generate_guide_messages()
        elif self.type == 1:
            # All tour times receive an email
            self.__generate_time_messages()
        elif self.type == 2:
            # All tour times receive an email but Saturdays get a separate email.
            self.__generate_time_messages(False)
            self.__generate_saturday_only_guide_messages()
        elif self.type == 3:
            # All tour times get an email (including Saturdays)
            self.__generate_time_messages(True)
        elif self.type == 4:
            self.__generate_guide_messages(True)
        else:
            raise Exception(f"{self.type} is not a valid email batch type (0-4)!")

        self.__generate_balked_messages()
    
    
    def __generate_guide_messages(self, include_saturday=False) -> None:
        """Generates a message for all tour guides containing their tour times, then adds that 
        message to the self.messages list for further use.
        """
        for guide in self.tour_guides:
            times = ", ".join(guide.assigned_times) if not include_saturday else ", ".join(guide.assigned_times + guide.assigned_saturdays)
            
            msg = Message(TO_GUIDE_SUBJECT, get_to_guide_body(guide.name, times), guide.email)
            self.__add_attachments(msg)
            self.__messages.append(msg)
    
    
    def __generate_time_messages(self, add_saturday=False) -> None:
        """Generates a message for all tour times containing that information, then adds that 
        message to the self.messages list for further use.
        """
        for time in self.tour_times:
            msg = Message(TO_TIME_SUBJECT, get_to_time_body(time.get_time_date()), 
                          time.get_emails(), CC_FIELD_EMAILS)
            self.__add_attachments(msg)
            self.__messages.append(msg)
        if add_saturday:
            for time in self.saturday_times:
                msg = Message(SATURDAY_SUBJECT, 
                              get_to_saturday_time_body(time.get_time_date()),
                              time.get_emails(), CC_FIELD_EMAILS)
                self.__add_attachments(msg)
                self.__messages.append(msg)
    
    
    def __generate_saturday_only_guide_messages(self):
        """Generates a message for all tour guides containing only their Saturday tour times, then 
        adds that message to the self.messages list for further use.
        """
        for guide in self.tour_guides:
            times = ", ".join(guide.assigned_saturdays)
            msg = Message(SATURDAY_SUBJECT, 
                          get_to_guide_saturday_only_body(guide.name, times), guide.email)
            self.__add_attachments(msg)
            self.__messages.append(msg)
    
    
    def __generate_balked_messages(self):
        """Generates the balked messages for guides that had some kind of scheduling error and adds
        those messages to the outgoing batch.
        """
        for guide in self.tour_guides:
            # Handle balked guides by sending them an error message.
            if guide in self.balked_assign or guide in self.balked_assign_saturday:
                msg = Message(BALK_SUBJECT, get_to_guide_balked_assign((guide in self.balked_assign), (guide in self.balked_assign_saturday)), guide.email)
                self.__add_attachments(msg)
                self.__messages.append(msg)
    
    
    def __add_attachments(self, msg: Message):
        """Adds all attachments to the passed message object.

        Args:
            msg (Message): The message on which to add the attachment.
        """
        for attachment in self.attachments:
            msg.add_attachment(attachment)
    
    
    def show_all(self) -> None:
        """Shows all of the messages in this batch as Outlook windows for further use.
        """
        for message in self.__messages:
            message.show()
    
    
    def send_all(self) -> None:
        """Sends all of the messages in this batch.
        """
        for message in self.__messages:
            message.send()
            