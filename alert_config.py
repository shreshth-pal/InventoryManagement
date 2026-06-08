from alert_listner import AlertListner


class AlertConfig:

    def __init__(self,listner:AlertListner,threshold:int):
        self.listner=listner
        self.threshold=threshold
    
    def getThreshold(self):
        return self.threshold
    def getListner(self):
        return self.listner