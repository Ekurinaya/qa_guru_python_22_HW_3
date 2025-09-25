import pytest
from selene import browser, be, have, by

@pytest.fixture
def browser_size():
    browser.driver.set_window_size(1400, 800)

def test_search(browser_size):
    browser.open('https://google.com')
    if browser.element(by.text('Принять все')).matching(be.visible):
        browser.element(by.text('Принять все')).click()
    browser.element('[name="q"]').should(be.blank).type('qa.guru').press_enter()
    browser.element('html').should(have.text('Об этой странице'))

def test_search_no_result():
    browser.open('https://ya.ru/')
    browser.element('[name="text"]').should(be.blank).type('ъъъееелллкккттт').press_enter()
    browser.element('.EmptySearchResults-Title').should(have.text('Ничего не нашли'))

# browser.element('[id="search"]').should(have.text('QA.GURU: Курсы тестировщиков'))

