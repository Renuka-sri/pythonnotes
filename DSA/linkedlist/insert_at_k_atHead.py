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
    def insert_ele_as_head(self,value):
        node=Node(value)
        temp=self.head
        self.head=node
        self.head.next=temp
    def insert_at_k(self,k,data):
        node=Node(data)
        temp1=self.head
        if k==1:
            self.insert_ele_as_head(42)
        if temp1 is None :
            self.head=node
            temp=self.head
            temp.next=None
            pass
        else:
            count=1
            while temp1:
                if count == k-1:
                    node.next=temp1.next
                    temp1.next=node
                    break
                count+=1
                temp1=temp1.next
            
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

print("linked list is:")
sll.display()
print()

print("linked list after adding heaad is:")
sll.insert_ele_as_head(5)
sll.display()
print()

print("linked list after adding element in kth position is:")
sll.insert_at_k(5,22)
sll.display()
print()











