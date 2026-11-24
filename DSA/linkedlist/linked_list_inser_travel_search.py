class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SingleLL:
    def __init__(self):
        self.head=None
        self.curr=None
    def insert(self,data):
        node = Node(data)
        if self.head is None:
            self.head=node
            self.curr=node
        else:
            self.curr.next=node
            self.curr=self.curr.next
    def length(self):
        temp=self.head
        count=0
        while temp:
            count+=1
            temp=temp.next
        print("length of sll is ",count)
    
    def srearch(self,target):
        temp=self.head
        count=0
        while temp:
            if temp.data == target:
                print("found the element",temp.data)
                return 
                
            temp=temp.next
        print("not found")
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,"-->",end="")
            temp=temp.next

sll=SingleLL()
sll.insert(10)
sll.insert(20)
sll.insert(30)
sll.insert(30)
sll.display()
sll.length()
sll.srearch(000)












