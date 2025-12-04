class AirConditioner:
    def __init__(self):
        self.temperatuer = 24
        self.state = "OFF"
        self.mode= "COOL"
        
        #تشغيل المكيف
        def turn_on(self):
            self.state="ON"
            print( " AC is now ON")
            
        #إطفاء المكيف
        def turn_off(self):
            self.state="OFF"
            print( "AC is now OFF")
            
        #نغيير المود
        def set_mode(self,mode):
            if mode in ["COOL" , "Heat","Auto"]:
                self.mode=mode
                print(f"Mode changed to {mode}")
            else:
                print("Invalied mode")
                
        # رفع درجة الحرارة
        def increase_temp(self):
            self.temperatuer +=1
            print(f"Temperatuer increase to {self.temperatuer}")
            
        #خفض درجة الحرارة
        def decrease_temp(self):
            self.temperatuer -=1
            print(f"temperatuer decreased to {self.temperatuer}")
            
        # طباعة الحالة
        def get_status(self):
            print( " AC STATUS ")
            print(f"state : {self.state}")
            print (f"mode : {self.moed}")
            print(f"temperatuer : {self.temperatuer}")
        
        
        ac = AirConditioner()
        ac.turn_on()
        ac.set_increase("heat")
        ac.increase_temp()
        ac.increase_temp()
        ac.decrease_temp()
        ac.get_status()

            
                