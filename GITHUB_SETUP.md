# Инструкция по загрузке проекта на GitHub

## Шаг 1: Создание репозитория на GitHub

1. Перейдите на [GitHub](https://github.com)
2. Войдите в свой аккаунт (или создайте новый)
3. Нажмите на кнопку "+" в правом верхнем углу
4. Выберите "New repository"
5. Заполните форму:
   - **Repository name**: `word_counter`
   - **Description**: "Программа для подсчета частей речи в русском тексте"
   - **Visibility**: Public (или Private по желанию)
   - **НЕ** ставьте галочки на "Add a README file", "Add .gitignore", "Choose a license"
6. Нажмите "Create repository"

## Шаг 2: Подключение локального репозитория к GitHub

После создания репозитория GitHub покажет инструкции. Выполните следующие команды в терминале:

```bash
# Добавьте удаленный репозиторий (замените YOUR_USERNAME на ваш username)
git remote add origin https://github.com/YOUR_USERNAME/word_counter.git

# Переименуйте ветку в main (если нужно)
git branch -M main

# Загрузите код на GitHub
git push -u origin main
```

## Шаг 3: Проверка загрузки

1. Обновите страницу репозитория на GitHub
2. Убедитесь, что все файлы загружены:
   - word_counter.py
   - test_text.txt
   - example_text.txt
   - README.md
   - .gitignore

## Шаг 4: Проверка истории коммитов

На странице репозитория:
1. Нажмите на количество коммитов (например, "4 commits")
2. Убедитесь, что все коммиты отображаются с правильными комментариями:
   - "Начальная реализация программы подсчета частей речи"
   - "Добавлен verbose режим для отображения найденных слов"
   - "Добавлена документация проекта"
   - "Добавлен дополнительный пример текста для тестирования"

## Альтернативный способ (через SSH)

Если вы настроили SSH ключи:

```bash
git remote add origin git@github.com:YOUR_USERNAME/word_counter.git
git branch -M main
git push -u origin main
```

## Дальнейшая работа с репозиторием

### Добавление новых изменений

```bash
# Внесите изменения в код
# Добавьте файлы в staging
git add .

# Создайте коммит
git commit -m "Описание изменений"

# Загрузите на GitHub
git push
```

### Клонирование репозитория на другой компьютер

```bash
git clone https://github.com/YOUR_USERNAME/word_counter.git
cd word_counter
```

## Полезные команды Git

```bash
# Просмотр статуса
git status

# Просмотр истории коммитов
git log --oneline

# Просмотр изменений
git diff

# Просмотр удаленных репозиториев
git remote -v
```

## Готово!

Ваш проект теперь доступен на GitHub по адресу:
`https://github.com/YOUR_USERNAME/word_counter`

Вы можете поделиться этой ссылкой с преподавателем или другими людьми.
