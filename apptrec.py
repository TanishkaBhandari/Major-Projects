import mysql.connector as mc
import matplotlib.pyplot as plt
import pandas as pd
def adddata():
               mconn=mc.connect(host='localhost',
                          user='root',
                          passwd='1234',
                          database='tanishka')
               md=mconn.cursor()
               mareaid=int(input('ENTER THE AREAID'))
               mloc=input('ENTER THE LOCATION')
               mdown=int(input('ENTER NUMBER OF DOWNLOADS'))
               macc=int(input('ENTER NUMBER OF ACCOUNTS'))
               mmale=int(input('ENTER NO. OF MALE ACCOUNTS'))
               mfem=int(input('ENTER NO. OF FEMALE ACCOUNTS'))
               myouth=int(input('ENTER USERS IN 15-35 AGE'))
               madult1=int(input('ENTER USERS IN 35-50 AGE'))
               madult2=int(input('ENTER USERS IN 50-64 AGE'))
               msenior=int(input('ENTER USERS IN 65+ AGE'))
               mrate=int(input('ENTER AVERAGE RATING'))
               msub=int(input('ENTER NO. OF SUBSCRIPTIONS'))
               mgoogle=int(input('ENTER GOOGLE DOWNLOADS'))
               mapple=int(input('ENTER APPLE DOWNLOADS'))
               mgetapp=int(input('ENTER GETAPPS DOWNLOADS'))
               q='insert into in_your_pocket(areaid,location,downloads,accounts,m_acc,f_acc,15_35age,35_50age,50_65age, 65andmore,avgrate_outof5,subscriptions,googledown,appledown,getappsdown) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);'
               v=(mareaid,mloc,mdown,macc,mmale,mfem,myouth,madult1,madult2,msenior,mrate,msub,mgoogle,mapple,mgetapp)
               md.execute(q,v)
               mconn.commit()

def updata():
                mconn=mc.connect(host='localhost',
                                 user='root',
                                 passwd='1234',
                                 database='tanishka')
                b=mconn.cursor()
                q='desc in_your_pocket;'
                b.execute(q)
                r=b.fetchall()
                df=pd.DataFrame(r)
                df.columns=['field','d1','d2','d3','d4','d5']
                df=df.drop('d1',axis=1)
                df=df.drop('d2',axis=1)
                df=df.drop('d3',axis=1)
                df=df.drop('d4',axis=1)
                df=df.drop('d5',axis=1)
                print(df)

                mfield=input('enter field to be updated')
                mvalue=input('enter value to be updated')
                mid=int(input('enter areaid to be updated'))
                ch=input('is the value a number? Y/N')
                if (ch.upper()=='Y'):
                               mvalue=int(mvalue)
                q='update in_your_pocket set '+mfield+' = %s where areaid = %s'
                v=(mvalue,mid)
                b.execute(q,v)
                mconn.commit()

def deldata():
                mconn=mc.connect(host='localhost',
                                 user='root',
                                 passwd='1234',
                                 database='tanishka')
                md=mconn.cursor()
                mid=int(input('enter areaid'))
                d='select * from in_your_pocket where areaid= %s'
                v=(mid,)
                md.execute(d,v)
                r=md.fetchall()
                print(r)
                ch=input('Are you sure you want to delete?(Y/N)')
                if (ch.upper()=='Y'):
                               s='delete from in_your_pocket where areaid= %s'
                               v=(mid,)
                               md.execute(s,v)
                               mconn.commit()
                               print('Record deleted')
                else:
                              print('Record not deleted')

def disdata():
               mconn=mc.connect(host='localhost',
                                user='root',
                                passwd='1234',
                                database='tanishka')
               md=mconn.cursor()
               d='select * from in_your_pocket;'
               md.execute(d)
               r=md.fetchall()
               df=pd.DataFrame(r)
               df.columns=['areaid','location','downloads','accounts','m_acc','f_acc','15_35age','35_50age','50_64age','65andmore','avgrate_outof5','subscriptions','googledown','appledown','getappsdown']
               print(df)

def bardata():
               mconn=mc.connect(host='localhost',
                                user='root',
                                passwd='1234',
                                database='tanishka')
               md=mconn.cursor()
               q='select accounts from in_your_pocket;'
               md.execute(q)
               r=md.fetchall()
               df1=pd.DataFrame(r)
               x='select location from in_your_pocket;'
               md.execute(x)
               y=md.fetchall()
               df2=pd.DataFrame(y)
               df1.columns=['accounts']
               df2.columns=['location']
               a=df2['location']
               b=df1['accounts']
               plt.bar(a,b,color=['r','b','g','blue'])
               plt.xlabel('LOCATIONS IN EAST DELHI')
               plt.ylabel('NO. OF ACCOUNTS')
               plt.title('AREA WISE USERS')
               plt.xticks(rotation=45)
               plt.show()

def avgdata():
               mconn=mc.connect(host='localhost',
                          user='root',
                          passwd='1234',
                          database='tanishka')
               md=mconn.cursor()
               print('DOWNLOADS')
               print ('RATING')
               print('SUBSCRIPTIONS')
               x=input('select field')
               if (x=='DOWNLOADS'):
                              q='select avg('+x+') from in_your_pocket;'
                              md.execute(q)
                              r=md.fetchall()
                              df=pd.DataFrame(r)
                              print(df)
                              mconn.commit()
               elif (x=='RATING'):
                              v='select avg(avgrate_outof5) from in_your_pocket;'
                              md.execute(v)
                              t=md.fetchall()
                              dx=pd.DataFrame(t)
                              print(dx)
                              mconn.commit()
               elif (x=='SUBSCRIPTIONS'):
                              s='select avg('+x+') from in_your_pocket;'
                              md.execute(s)
                              d=md.fetchall()
                              sx=pd.DataFrame(d)
                              print(sx)
                              mconn.commit()

def diffdata():
               mconn=mc.connect(host='localhost',
                          user='root',
                          passwd='1234',
                          database='tanishka')
               md=mconn.cursor()
               q='select location,(downloads-accounts) from in_your_pocket;'
               md.execute(q)
               r=md.fetchall()
               df=pd.DataFrame(r)
               print('DIFFERENCE BETWEEN NUMBER OF DOWNLOADS AND ACCOUNTS')
               print(df)
               mconn.commit()
               
               
                              
