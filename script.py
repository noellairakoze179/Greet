class Greet:
  def __init__(self,name):
    self.name=name


  def greet(self):
    return f"hello,{self.name}!  nice to meet you."

if __name__ == "__main__":
  u = input ("please enter your name: ")
  g = Greet(u)
  print(g.greet())
