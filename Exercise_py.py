# def delivery_total(subtotal, fee=40, free_at=500):
#     if subtotal < 500:
#         return subtotal + fee
#     else:
#         return subtotal
    
# print(delivery_total(499)) 
# print(delivery_total(500)) 
# print(delivery_total(free_at=800, subtotal=500, fee=25))

# class Player:
#     def __init__(self, name):
#         self.name = name 
#         self.points = 0
    
#     def earn(self,amount):
#         self.points = self.points + amount

#     def spend(self, amount):
#         if self.points >= amount:
#             self.points = self.points - amount
#             return True
#         return False


# a, b = Player("Mai"), Player("Nok")
# a.earn(2)
# a.earn(3)

# print(a.spend(6), a.points, b.points) 
# print(a.spend(5), a.points)

# class Cart:
#     def deliver_total(subtotal, fee=40, free_at=500):
#         if subtotal < free_at:
#            return subtotal + fee
#         return subtotal
    
#     class OrderLine:
#         def __init__(self, name, price , qty):
#             self.name = name 
#             self.price = price 
#             self.qty = qty
            
#         def subtotal(self):
#             return self.price * self.qty
        
# class Cart:
#     def __init__(self):
#         self.line = []
        
#     def add(self,line):
#         self.line.append(line)
        
#     def subtotal
    



# cart, other = Cart(), Cart()
# cart.add(OrderLine("Tea", 60, 2))
# print(cart.subtotal(), cart.total()) 
# cart.add(OrderLine("Rice", 190, 2))
# print(len(cart), cart.subtotal(), cart.total()) 
# print(cart.total(free_at=600), other.total())

# (8)

class TransitPass:
    fare = 30
    def cost(self, rides):
        return self.fare * rides



a, b = TransitPass(), TransitPass()
b.fare = 20
TransitPass.fare = 35

print(a.cost(2), b.cost(2)) 
del b.fare
print(a.cost(2), b.cost(2))

# (5)

def make_tally(start=0):
    total = start 
    def add(amount=1):
        nonlocal total
        total += amount
        return total
    return add

red = make_tally()
blue = make_tally(10)
print(red(), red(2)) # 1 3
print(blue(), red())
