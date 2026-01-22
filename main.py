from admin import Admin

def main():
    ch = 0
    while(ch != '2'):
        print('''-----EMPLOYEE MANAGEMENT SYSTEM-----
        1. Login
        2. Exit
        ''')
        ch = input('Enter option:')
        if(ch == '1'):
            uname = input('Enter username:')
            passw = input('Enter password:')
            if(uname == 'admin' and passw == '1234'):
                print('Loggedin successful...')
                ad1 = Admin()
            else:
                print('Invalid credentials..')

        elif(ch == '2'):
            print('Thank you!')
        else:
            print('Invalid choice...')

if(__name__ == '__main__'):
    main()