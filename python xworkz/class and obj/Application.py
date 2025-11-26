from unicodedata import category


class application:

    def __init__(self,application_name,catogary,company,app_size,no_of_users,ratings):
        self.application_name = application_name
        self.catogary = catogary
        self.company = company
        self.app_size = app_size
        self.no_of_users = no_of_users
        self.ratings = ratings

    def signup(self):
        print(f"signup done,{self.application_name}")
    def login(self):
        print(f"Welcome To {self.application_name}")
    def logout(self):
        print("thank you for using this application")

    def info(self):
        print(self.application_name,"\n",self.catogary,"\n",self.company,"\n",self.app_size,"\n",self.no_of_users,"\n",self.ratings)
app1=application("instagram","socialmedia","meta",42.47,1000,4.4)
app2=application("facebook","socialmedia","meta",23.34,2000,5.0)
app3=application("whatsapp","socialmedia","meta",28.3,1500,4.7)
app4=application("flipkart","shopping","meta",24.7,4000,3.7)

app1.signup()
app1.login()
app1.logout()
app2.info()

