# Author: Jared Contant
# Since: 2026-05-10
# Description: Contains functions related to sending emails when tour times are assgined.

from tour_guide import TourGuide
from tour_time import TourTime

from appscript import app, k
from mactypes import Alias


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
        if self.sent: pass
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
        if self.sent: pass
        p = Alias(path)
        self.msg.make(new=k.attachment, with_properties={k.file: p})
    
    
    def show(self) -> None:
        """Shows the message in an Outlook window on the screen. 
        NOTE: Not functional after the message is sent.
        """
        if self.sent: pass
        self.msg.open()
        self.msg.activate()
    
    
    def send(self) -> None:
        """Instantly sends this message. Blocks future modification.
        """
        self.msg.send()
        self.sent = True
