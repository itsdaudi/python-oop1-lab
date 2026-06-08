#!/usr/bin/env python3
#a class to represent a coffee 
class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price
#properties
    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        #allowed sizes are small, medium, large
        allowed_sizes = ["small", "medium", "large"]
        if value in allowed_sizes:
            self._size = value
        else:
            print("size must be small, medium, or large")

    def tip(self):
        print("This coffee is great, here's a tip!") 
        #price increase by 1
        self.price += 1                  
    pass