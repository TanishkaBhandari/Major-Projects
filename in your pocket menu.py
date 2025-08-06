import apptrec as atr
n=1
while n==1:
               print('----------IN YOUR POCKET STATISTICS----------')
               print('*********************************************************')
               print('--------------------DATA MENU--------------------------')
               print('CHOOSE YOUR PREFERRED PROGRAM FROM THE GIVEN OPTIONS:')
               print('TABLE : in_your_pocket')
               print('1) Add records to the table')
               print('2) Update records of the table')
               print('3) Delete record of the table')
               print('4) Display records of the table')
               print('5) Create a bar chart showing area wise users')
               print('6) Mean')
               print('7) Difference b/w downloads and accounts')
               print('8) EXIT MENU')
               ch=int(input('ENTER YOUR CHOICE FROM THE MENU'))
               if(ch==1):
                              atr.adddata()
               if (ch==2):
                              atr.updata()
               if (ch==3):
                              atr.deldata()
               if (ch==4):
                              atr.disdata()
               if (ch==5):
                              atr.bardata()
               if (ch==6):
                              atr.avgdata()
               if (ch==7):
                              atr.diffdata()
               if (ch==8):
                              n=0
