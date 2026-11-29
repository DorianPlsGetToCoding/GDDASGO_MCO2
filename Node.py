class Node:
	def __init__(self, x, y):
		self.x = x
		self.y = y
		self.ID = -1 
		self.connected = []
		self.type = ""
        
	def addtoConnected(self, targetID):
	    if targetID in self.connected:
	        return
	    self.connected.append(targetID)