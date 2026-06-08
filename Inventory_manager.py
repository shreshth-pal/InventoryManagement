import threading

from warehouse import Warehouse


class Inventory:
    

    def __init__(self,warehouseList:list[Warehouse]):
        self.warehouses:dict[str,Warehouse]={}
    
        for warehouse in warehouseList:
            self.warehouses[warehouse.id]=warehouse
    
    
    def getWarehousesWithAvailability(self,itemID,quantity)->list[str]:
        res=[]
        for id,w in self.warehouses.items():
             if w.checkAvailability(itemID,quantity):
                  res.append(id)
        return res
        
             

    def addStock(self,WarehouseID,itemID,quantity)->bool:
        if WarehouseID not in self.warehouses:
            raise LookupError
        return self.warehouses[WarehouseID].addStock(itemID,quantity)

    def removeStock(self,WarehouseID,itemID,quantity)->bool:
        if WarehouseID not in self.warehouses:
            raise LookupError
        return self.warehouses[WarehouseID].removeStock(itemID,quantity)
        
             

    def transferStock(self,srcID,destID,itemID,quantity)->bool:
        if destID not in self.warehouses or srcID not in self.warehouses:
            return LookupError
        if quantity <=0 :
            return False
        if srcID == destID:
            return False

        firstlock=self.warehouses[min(srcID,destID)]
        secondlock=self.warehouses[max(srcID,destID)]

        try:
            with firstlock.lock:
                with secondlock.lock:
                    self.warehouses[srcID].removeStock(itemID,quantity)
                    self.warehouses[destID].addStock(itemID,quantity)

            return True
        except:
            return False
    
    def setLowStockAlert(self,warehouseID,itemID,threshold,Listener)->bool:
        if warehouseID not in self.warehouses:
            return LookupError
        self.warehouses[warehouseID].setLowStockAlert(itemID,threshold,Listener)


