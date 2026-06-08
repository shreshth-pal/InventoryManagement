from abc import ABC, abstractmethod


class AlertListner(ABC):
    @abstractmethod
    def onLowStock(self,warehouseID,itemID,currentQuantity):
        pass       

class EmailListner(AlertListner):
    def onLowStock(self,warehouseID, itemID, currentQuantity):
        print(f"Item ID: {itemID}")
        print(f"Quantity: {currentQuantity}")
        print("needs to be added asap!!")
        print(f"for Warehouse: {warehouseID}")





