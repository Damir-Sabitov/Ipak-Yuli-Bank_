from pages.home_page import HomePage
from pages.home_page import language_name


#тест на переключение языка с русского на узбекский
def test_change_language():
    page=HomePage('Uzbek')
    page.open_browser()
    page.click_change_language_button()
    page.choose_language()
    assert page.language_button_name()==language_name.Uzbek.value





