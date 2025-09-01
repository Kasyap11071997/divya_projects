# from selenium.webdriver.chrome import webdriver
#
#
# class LoginPage(BrowserUtils):
#     def __init__(self,driver):
#         self.driver = driver
#         self.username = (By.ID,"username")
#         self.passowrd = (By.ID,"password")
#         self.button = (BY.ID,"button")
#
#
#
#
#     def Login(self,driver,username,password):
#         self.driver.find_element(*self.username).sendkeys(username)
#         self.driver.find_element(*self.password).sendkeys(password)
#         self.driver.find_element(*self.button).click()
#         shop_page = ShopPage(self.driver)
#         return shop_page
#
# file_path = "C:\Users\dgattupalle\PycharmProjects\PythonProject\test_data.json"
# with open(file_path) as file:
#     content = json.load(file)
#     test_list = content["data"]
#
# @pytest.mark.parameterize("test_list_item",test_list)
# def teste2e(browserInstance):
#     driver = browserInstance
#     login_page = LoginPage(driver)
#     print(login_page.getTitle())
#     shop_page = login_page.Login(test_list_item["user_input"], test_list_item["password"])
#     print(shop_page.getTitle())
#
# def pytest_addOption(parser):
#     parser.addOption(-------)
#
# @pytest.fixture(scope = "function")
# def browserInstance(request):
#     global driver
#     browser_name = request.config.getOption("browser_name")
#     if browser_name == "chrome":
#         driver = webdriver.chrome()

# class Vehicle:
#     def name(self,max_speed,mileage):
#         pass
#
# veh = Vehicle()
# print(veh.name(50,12))
# #print(veh.mileage)

# class Area:
#     def __init__(self):
#         pass
#     def rectangle(self,length,breadth):
#         res = length*breadth
#         return res
#     def triangle(self,height,width):
#         res1 = 0.5*height*width
#         return res1
# ar = Area()
# print(ar.rectangle(4,5))
# print(ar.triangle(2,4))

# class Shape:
#     def __init__(self):
#         pass
#     def area(self):
#         pass
# class Circle(Shape):
#     def area(self,radius):
#         res = pow(radius,2)
#         return res
# class Square(Shape):
#     def area(self,side):
#         res1 = pow(side,2)
#         return res1
# c = Circle()
# print(c.area(3))


class Shape:
    def area(self):
        raise NotImplementedError("Area method must be implemented by subclasses")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return pow(self.radius,2)*3.14



class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return pow(self.side,2)


# Example of polymorphism
shapes = [Circle(5), Square(7), Circle(3)]

for shape in shapes:
    print(shape.area())  # Output: 78.53975, 49, 28.27431


