import json

import pytest
from playwright.sync_api import Playwright

from pageObjects.login import LoginPage
from utils.apiBase import APIUtils

# JsonFile --> util --> access into test
with open('data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.parametrize('user_credentials',user_credentials_list)
def test_e2e_web_api(playwright:Playwright, browserinstance, user_credentials):
    userName = user_credentials['userEmail']
    userPassword = user_credentials['userPassword']


    #create order > orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright,user_credentials)

    #login
    loginPage = LoginPage(browserinstance) #object for loginpage class
    loginPage.navigate()
    dashboardPage = loginPage.login(userName,userPassword)



    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    orderDetailsPage = orderHistoryPage.selectOrder(orderId)
    orderDetailsPage.verifyOrderMessage()




