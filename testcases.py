



from Inventory_manager import Inventory
from alert_listner import EmailListner
from warehouse import Warehouse

w1=Warehouse("West-1")
e1=Warehouse("East-1")
m=Inventory([w1,e1])
l=EmailListner()

def testNegativeInventory():
    m.addStock("West-1","MAGGI",5)
    val=m.removeStock("West-1","MAGGI",6)
    print(val)
    

def transferInventoryAvailable():
    m.addStock("East-1","MAGGI",3)
    m.transferStock("West-1","East-1","MAGGI",4)
    print(w1.inventory)
    print(e1.inventory)
    print(m.getWarehousesWithAvailability("MAGGI",7))

def lowstockalert():
    m.setLowStockAlert("West-1","MAGGI",100,l)
    m.addStock("West-1","MAGGI",100)
    m.removeStock("West-1","MAGGI",100)

def Multiplethreads():
    pass

def main():
    testNegativeInventory()
    transferInventoryAvailable()
    lowstockalert()

if __name__ == '__main__':
    main()