class description:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    def statement(self):
        print(f"My name is {self.name}.\nI am {self.age} years old.\nMy gender is {self.gender}.")

class course(description):
    def __init__(self, name, age, gender,course):
        super().__init__(name, age, gender)
        self.course=course

    def additionalStatement(self):
        print(f"My course is {self.course}.")

class location(course):
    def __init__(self,name,age,gender,course,location):
        super().__init__(name,age,gender,course)
        self.location=location

    def moreAdditionalSatatement(self):
        print(f"I live in {self.location}.")

sam=description("Samuel Karitie",21,"male")
naya=description("Teresia Kuria",20,"female")
deno=course("Dennis Kimani",21,"male","Mechanical Engineering")
zunye=location("Bill Odhiambo",20,"male","Forensic Science","Utawala")
sam.statement()
naya.statement()
deno.statement()
deno.additionalStatement()
zunye.statement()
zunye.additionalStatement()
zunye.moreAdditionalSatatement()
