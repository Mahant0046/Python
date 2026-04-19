# 1.Duck typing :there is saying that if a bird which is walking like duck quarking like 
# duck and swiming like duck then it should be duck if there is function which has the method

class pycharm:
    def execute(self):
        print("Running")
        print("Executing...")

class M_editor:
    def execute(self):
        print("Spell check")
        print("Intellises")
        print("User friendily")
        print("Running")
        print("Executing...")


class laptop:
    def code(self,ide):
        ide.execute()

# idle=pycharm()
idle=M_editor()
lap=laptop()
lap.code(idle)

