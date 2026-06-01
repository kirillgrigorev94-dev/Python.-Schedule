import schedule
import time
from datetime import datetime

def job():
    # Формируем сообщение
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    message = f"Напоминание: пора сделать перерыв! Время: {current_time}"
    
    # Выводим в консоль
    print(message)
    
    # Записываем в лог-файл 
    with open("reminder_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(f"{message}\n")

# Каждые 5 минут
# schedule.every(5).minutes.do(job)

# Каждый день в 09:00
schedule.every().day.at("09:00").do(job)

# Бесконечный цикл для проверки расписания
while True:
    schedule.run_pending()
    time.sleep(60)