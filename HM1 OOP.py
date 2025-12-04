class book:
    def __init__(self , Title, Author,Year,Price):
        self.Title=Title
        self.Author=Author
        self.Year=Year
        self.Price=Price
        
        def display_info(self):
            print( f"Book title : {self.Title}")
            print( f"Authors name : {self.Author}")
            print( f"Year of publication : {self.Year}")
            print( f"Book price : {self.Price}")
            
            def discount(self , precent):
                self.Price -= self.Price *(precent / 100)
                
                Book1 = book ( "ali" , " aaaa" , 1234,60)
                Book2 = book ( "sam" , " ssss" , 2133,120)
                Book3 = book ( "ahmed" , " xxxx" , 9088,180)
                
                
                print ( " قبل الخصم \n")
                Book1.display_info()
                Book2.display_info()
                Book3.display_info()
                
                print ( " بعد الخصم \n")
                Book1.discount(20)
                Book2.discount(20)
                Book3.discount(20)
                
                print ( " قبل الخصم \n")
                Book1.display_info()
                Book2.display_info()
                Book3.display_info()
                