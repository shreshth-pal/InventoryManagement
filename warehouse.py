from collections import defaultdict
import threading

from alert_config import AlertConfig


class Warehouse:
    

    def __init__(self,warehouseID:str):
        self.id=warehouseID
        self.inventory:defaultdict(int)={}
        self.alertConfigs:dict[str,list[AlertConfig]]={}
        self.lock=threading.RLock()
    
    def addStock(self,itemID,quantity)->None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        alerts=[]
        with self.lock:
            old_q=self.inventory.get(itemID,0)
            self.inventory[itemID]=old_q+quantity
            new_q=self.inventory[itemID]
            alerts=self._getAlertsToFire(itemID,old_q,new_q)
        
        if alerts == None:
            return
        for alert in alerts:
            listner=alert.getListner()
            listner.onLowStock(self.id,itemID,new_q)


    def removeStock(self,itemID,quantity)->bool:
        
        alerts=[]
        with self.lock:
            if itemID not in self.inventory:
                return False
            if quantity > self.inventory[itemID]:
                return False
            old_q=self.inventory.get(itemID,0)
            self.inventory[itemID]=old_q-quantity
            new_q=self.inventory[itemID]
            alerts=self._getAlertsToFire(itemID,old_q,new_q)

        if alerts == None:
            return
        for alert in alerts:
            listner=alert.getListner()
            listner.onLowStock(self.id,itemID,new_q)

    def getStock(self,itemID)->int:
        with self.lock:
            if itemID not in self.inventory:
                return 0
            else:
                return self.inventory[itemID]
    def checkAvailability(self,itemID,quantity)->bool:
        with self.lock:
            if itemID not in self.inventory or self.inventory[itemID]<quantity :
                return False
            else:
                return True

    def setLowStockAlert(self,itemID,threshold,listner)->bool:
        if listner is None:
            return False
        with self.lock:
            if itemID not in self.alertConfigs:
                self.alertConfigs[itemID]=[]
            self.alertConfigs[itemID].append(AlertConfig(listner,threshold))
    
    def _getAlertsToFire(self,itemID,oldQuantity,newQuantity)->list[AlertConfig]:
        alerts=[]
        if itemID in self.alertConfigs:
            for cf in self.alertConfigs[itemID]:
                threshold=cf.getThreshold()
                if newQuantity< threshold and oldQuantity >= threshold:
                    alerts.append(cf)
        return alerts
    




