import logging

# Logger yaratish
logger = logging.getLogger(__name__)

# Logger uchun konfiguratsiya
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Logger uchun funksiyalar
def info(message):
    logger.info(message)

def warning(message):
    logger.warning(message)

def error(message):
    logger.error(message)

def critical(message):
    logger.critical(message)
```

```python
# Loggerdan foydalanish misoli
if __name__ == '__main__':
    info('Logger yaratildi')
    warning('Xatolik ro\'y berdi')
    error('Kritik xatolik ro\'y berdi')
    critical('Server down')
```

```python
# Logger uchun filega yozish
import logging

# Logger yaratish
logger = logging.getLogger(__name__)

# Logger uchun konfiguratsiya
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filename='logger.log'
)

# Logger uchun funksiyalar
def info(message):
    logger.info(message)

def warning(message):
    logger.warning(message)

def error(message):
    logger.error(message)

def critical(message):
    logger.critical(message)
```

```python
# Loggerdan foydalanish misoli
if __name__ == '__main__':
    info('Logger yaratildi')
    warning('Xatolik ro\'y berdi')
    error('Kritik xatolik ro\'y berdi')
    critical('Server down')
