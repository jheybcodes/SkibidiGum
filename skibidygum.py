import os
import cmd
import shutil


def main():
    SkibidiGum().cmdloop()

class SkibidiGum(cmd.Cmd):
    # prompt
    def preloop(self):
        self.prompt=f"[{os.getcwd()}]:3 "

    # updating prompt per command
    def postcmd(self, stop, line):
        self.prompt=f"[{os.getcwd()}]:3 "
        return stop

    def do_bounce(self,arg):
        return True

    def do_spy(self,file):
        try:
            print(open(file,'r').read())
        except (OSError,UnicodeDecodeError) as e:
            print(e)
    
    def do_spawn(self,file):
        try:
            open(file,"x").close()
        except OSError as e:
            print(e)

    def do_ditch(self,file):
        try:
            os.remove(file)
        except OSError as e:
            print(e)

    def do_yoink(self,arg):
        try:
            source,destination = arg.split()
            os.rename(source,destination)
        except (ValueError,OSError) as e:
            print(e)
    
    def do_fry(self,folder):
        try:
            shutil.rmtree(folder)
        except OSError as e:
            print(e)

    def do_slide(self,folder):
        try:
            os.chdir(folder)
        except:
            print('CHUD(CHange Ur Dir)  alert - massive L')

    def do_aura(self,arg):
        print(os.getcwd())

    def do_cook(self,folder):
        try:
            os.mkdir(folder)
        except:
            print("negative rizz cant cook -skill issue")
    def do_spill(self,folder):
        try:
            for item in os.listdir(folder):
                 print(item)        
        except:
            print("Used spill command badly no cap no cap ")
if __name__=='__main__':
    main()