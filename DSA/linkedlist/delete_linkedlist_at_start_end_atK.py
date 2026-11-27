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
    
    def delete_first(self):
        temp=self.head
        self.head=temp.next
    def delete_last(self):
        temp=self.head
        while temp.next.next:
            temp=temp.next
        temp.next=None
    def delete_at_k(self,k):
        count=1
        prev=None
        if k==1:
            self.delete_first()
            return 
        else:
            temp=self.head
            while temp:
                if count==k:
                    prev.next=prev.next.next
                    break
                    
                count+=1
                prev=temp
                temp=temp.next
    def delete_using_value(self,value):
        
        prev=None
        temp=self.head
        if value == temp.data:
            temp=self.head
            self.head=temp.next
        else:
            while temp:
                if value == temp.data:
                    prev.next=prev.next.next
                    break
                prev=temp
                temp=temp.next
                
        
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,"-->",end="")
            temp=temp.next

sll=SingleLL()
sll.insert(10)
sll.insert(20)
sll.insert(30)
sll.insert(40)
sll.insert(50)
sll.insert(60)
sll.insert(70)
print("before deletion of head element")
sll.display()
print()
print("after deletion of head element")
sll.delete_first()
sll.display()
print()
print("after deletion of last  element")
sll.delete_last()
sll.display()
print()
print("after deletion using value")
sll.delete_using_value(20)
sll.display()
print()
print("after deletion at 5->60")
sll.delete_at_k(5)
sll.display()
print()
print("after deletion at 3")
sll.delete_at_k(2)
sll.display()











