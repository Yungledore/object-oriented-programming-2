class Employee:
    # initializing (Constructor)

    def __init__(self):
        print('Employee called')

    
    # Deleting (destructor)

    def __del__(self):
        print('Destructor called, Employee deleted')


obj = Employee()
del obj