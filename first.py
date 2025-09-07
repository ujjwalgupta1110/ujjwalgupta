# print("Hello")
# print(54)
# print('"world",54 ,1250')


# a = 10.73
# print(a + 12)


# b = 10
# b = b +12
# print(b)


#singly linked list
class Node:
    def __init__(self,item = None,next=None):
        self.item=item
        self.next= next
class SLL:
    def __init__(self,start=None):
        self.start=start  

    def is_empty(self):
        return self.start==None 

    def insert_at_start(self,data):
        new_node=Node(data)
        new_node.next=self.start
        self.start=new_node  
    def insert_at_last(self,data):
        new_node=Node(data)          
                