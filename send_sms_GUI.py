from kivymd.uix.screen import MDScreen
from kivy.core.window import Window
from kivymd.app import MDApp
from kivy.uix.image import Image
from kivymd.uix.button import MDFillRoundFlatIconButton, MDFillRoundFlatButton
from kivymd.uix.textfield import MDTextField
from kivymd.toast import toast

import http.client
import json

conn = http.client.HTTPSConnection("e158qq.api.infobip.com")

class SendSMS(MDApp):

    def sendSMS(self, args):

        payload = json.dumps({
            "messages": [
                {
                    "destinations": [{"to":self.numberInput.text}],
                    "from": "MUTUALFBN",
                    "text": self.messageInput.text
                  }]
                })
        headers = {
            "Authorization": "App 7a2a7542f2bffdf24b7a0f5da7ac9f70-db013ea6-a53e-4acf-b64d-d884df495cd7",
            "Content-Type": "",
            "Accept": "application/json"
        }

        conn.request("POST", "/sms/2/text/advanced", payload, headers)
        res = conn.getresponse()
        data = res.read()
        print("SMS Sent\n\n"+ data.decode("utf-8"))

        self.numberInput.text = ""
        self.messageInput.text = ""
        toast("SMS Message Sent")



    def build(self):
        screen = MDScreen()
        Window.set_icon("images/logo.png")
        self.icon="images/logo.png"
        Window.size=(400, 500)
        self.title = "Send SMS Application in Python"

        
        self.add_app_icon=Image(
            source = "images/logo.png",
            pos_hint = {"center_y": 0.8}
        )
        screen.add_widget(self.add_app_icon)

        self.numberInput = MDTextField(
            size_hint = (0.8, 1),
            pos_hint = {"center_x": 0.5, "center_y": 0.6},
            font_size = 20, 
            hint_text = "Phone Number"        
        )
        screen.add_widget(self.numberInput)

        self.messageInput = MDTextField(
            size_hint = (0.8, 1),
            pos_hint = {"center_x": 0.5, "center_y": 0.4},
            font_size = 24,
            multiline = True,  
            hint_text = "Message"
        )
        screen.add_widget(self.messageInput)

        self.btnsendSMS = MDFillRoundFlatIconButton(
        text="                     Send                     ",
        font_size = 34,
        pos_hint = {"center_x": 0.5, "center_y": 0.16},
        on_press = self.sendSMS 
       )
        screen.add_widget(self.btnsendSMS) 
        
        return screen       

SendSMS().run()