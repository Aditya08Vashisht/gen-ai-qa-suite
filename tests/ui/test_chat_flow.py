from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestChatUI:
    """Basic UI Tests using Selenium"""
    
    def test_page_loads(self, driver, chatbot_url):
        """Test chatbot page loads successfully"""
        driver.get(chatbot_url)
        assert driver.title != ""
        
        # Wait for chat input to be visible
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "message-input"))
        )
    
    def test_send_message(self, driver, chatbot_url):
        """Test sending a message and receiving response"""
        driver.get(chatbot_url)
        
        # Find input and send button
        input_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "message-input"))
        )
        send_btn = driver.find_element(By.ID, "send-btn")
        
        # Send message
        input_field.send_keys("What is Python?")
        send_btn.click()
        
        # Wait for response to appear
        response = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CLASS_NAME, "bot-response"))
        )
        
        assert response.is_displayed()
        assert len(response.text) > 0
    
    def test_message_history(self, driver, chatbot_url):
        """Test multiple messages appear in history"""
        driver.get(chatbot_url)
        
        messages_to_send = ["Hi", "How are you?", "Tell me about AI"]
        
        for msg in messages_to_send:
            input_field = driver.find_element(By.ID, "message-input")
            send_btn = driver.find_element(By.ID, "send-btn")
            input_field.send_keys(msg)
            send_btn.click()
            
            # Wait for response
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "bot-response"))
            )
        
        # Check message count
        all_messages = driver.find_elements(By.CLASS_NAME, "message-pair")
        assert len(all_messages) >= len(messages_to_send)