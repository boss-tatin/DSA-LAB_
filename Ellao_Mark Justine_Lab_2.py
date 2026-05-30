#Create a class that is used as the basis for the Node object 
class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None
        


def insertNodeAtTheBeggining(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
            
node1 = Node("hawak ko ang beat")
head = node1
insertNodeAtTheBeggining('aray ko')

def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
     
    if(head == None):
         head = newNode
    else:
        current = head
        while(current.next != None):
             current = current.next
        current.next = newNode
   

def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next

def insertNodeafterGivenNode(data, node):
    global head
    newNode = Node(data)
     
    if(head == None):
         head = newNode
    else:
         current = head
         prev = head
         
         while(prev.data != node):
          prev = current
          current = current.next
          
          if(current == None):
              print ("The node does not exist")
              return
           
    newNode.next = current
    prev.next = newNode


        
node = Node("hawak ko ang beat")
head = node1 

insertNodeAtTheBeggining("aray ko")
insertNodeAtTheBeggining("bumalik kana sakin")
insertNodeAtTheBeggining("magaan naba ang iyong pag hinga?")

insertNodeAtTheEnd("ano")
insertNodeAtTheEnd("tara?")

insertNodeafterGivenNode("duby chewy pookie", "hawak ko ang beat")
traverseLinkedList()
