from config import storage
import mysql.connector

class Datastore:
    def __init__(self):
        if(storage == 'Dictionary'):
            self.empdata = {}
            print('Dictionary created...')
        else:
            self.connectDB()
            print('Database connected...')

    def addData(self, emp):
        if(storage == 'Dictionary'):
            self.empdata[emp.id] = emp.toTuple()
        else:
            sql = 'insert into emp(id, name, salary, dept) values(%s, %s, %s, %s)'
            values = (emp.id, emp.name, emp.sal, emp.dept)  #emp.toTuple()
            self.cursor.execute(sql, values)
            self.conn.commit()

        return 'Data added successfully.'
    
    def showAllData(self):
        if(storage == 'Dictionary'):
            return self.empdata.values()
        else:
            sql = 'select * from emp'
            self.cursor.execute(sql)
            self.empdata = self.cursor.fetchall()
            return self.empdata
    
    def getData(self, id):
        if(storage == 'Dictionary'):
            if(id in self.empdata):
                return self.empdata[id]
            else:
                return None
        else:
            sql = 'select * from emp where id = %s'
            self.cursor.execute(sql, (id, ))
            self.empdata = self.cursor.fetchone()
            return self.empdata
    
    def updData(self, emp):
        if(storage == 'Dictionary'):
            self.empdata[emp.id] = emp.toTuple()
        else:
            sql = 'update emp SET name=%s, salary=%s, dept=%s where id=%s'
            values = (emp.name, emp.sal, emp.dept, emp.id)
            self.cursor.execute(sql, values)
            self.conn.commit()
        return 'Data updated successfully.'

    def delData(self, id):
        if(storage == 'Dictionary'):
            self.empdata.pop(id)
        else:
            sql = 'delete from emp where id=%s'
            self.cursor.execute(sql, (id, ))
            self.conn.commit()

        return 'Data deleted successfully.'
    
    def connectDB(self):
        try:
            self.conn = mysql.connector.connect(
                host = 'localhost',
                user = 'root',
                password = '1137',
                database = 'fbs'
            )
        
        except mysql.connector.errors.ProgrammingError as e:
            if('unknown database' in e.msg.lower()):
                conn = mysql.connector.connect(
                    host = 'localhost',
                    user = 'root',
                    password = '1137'
                )

                sql = 'create database fbs'
                cursor = conn.cursor()
                cursor.execute(sql)
                cursor.close()
                conn.close()

                self.conn = mysql.connector.connect(
                    host = 'localhost',
                    user = 'root',
                    password = '1137',
                    database = 'fbs'
                )
                sql = 'create table emp(id varchar(10), name varchar(50), salary int, dept varchar(50))'
                self.cursor = self.conn.cursor()
                self.cursor.execute(sql)
            else:
                print('Other error raised in mysql connection...')

        except:
            print('Something went wrong...')
        
        else:
            self.cursor = self.conn.cursor()

if(__name__ == '__main__'):
    from employee import Employee
    emp = Employee(101, 'Rajesh', 50000, 'Software developer')

    ds = Datastore()
    ds.addData(emp)
    data = ds.showAllData()
    print(data)