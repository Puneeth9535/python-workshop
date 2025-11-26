class Mobile:

    def callings(self):
        print("Invoking calling function")

    def sms(self):
        print("Invoking sms function")

    def games(self):
        print("Invoking games function")


class iphone_15(Mobile):

    def cam(self):
        print("Invoking cam method")

    def music(self):
        print("Invoking music method")

    def video_call(self):
        print("Invoking video call method")

iphone15 = iphone_15()
iphone15.music()
iphone15.callings()
iphone15.sms()
iphone15.games()
iphone15.cam()
iphone15.video_call()





