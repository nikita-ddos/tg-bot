from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    FSInputFile
)
from aiogram.fsm.state import State, StatesGroup
import aiohttp
import asyncio

from forms.user import Form
from aiogram.fsm.context import FSMContext
import os
import aiosqlite


router = Router()


subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Ваше стандартное сообщение")
                except Exception:
                    pass
            
        await asyncio.sleep(10)


@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет!\n"
        "Я могу помочь с рассылкой!\n\n"
        "Комманды:\n"
        "/subscribe - подписаться на уведомления\n"
        "/unsubscribe - отписаться от уведомлений\n" 
        "/subscribers - список подписчиков\n"
    )

@router.message(Command("subscribe"))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer("Вы подписались")

@router.message(Command("unsubscribe"))
async def unsubscribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer("Вы отписались от подписки!")


@router.message(Command("subscribers"))
async def subscribe_cmd(message: Message):
    if not subscribers:
        await message.answer("Пока никто не подписался!")
        return
    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"{uid}\n"
    await message .answer(text)

# ---- db functions

# DB_NAME = "db.sql"

# async def init_db():
#     async with aiosqlite.connect(DB_NAME) as db:
#         await db.execute("""
#             CREATE TABLE IF NOT EXISTS users (
#                          id INTEGER PRIMARY KEY,
#                          full_name TEXT,
#                          age INTEGER
#                          )
#                          """)
#         await db.commit()


# async def add_user(full_name, age):
#     async with aiosqlite.connect(DB_NAME) as db:
#         await db.execute("INSERT INTO users (full_name, age) VALUES(?, ?)", (full_name, age))
#         await db.commit()

# async def get_users():
#     async with aiosqlite.connect(DB_NAME) as db:
#         cursor = await db.execute("SELECT full_name, age FROM users")
#         result = await cursor.fetchall()
#         return result

# --- end of db functoins and creations

# @router.message(Command("start"))
# async def start(message: Message):
#     await init_db()
#     await message.answer("Привет!\nПропишите комманду: /reg AGE")

# @router.message(Command("reg"))
# async def reg(message: Message):
#     parts = message.text.strip().split()

#     if len(parts) != 2 or not parts[1].isdigit():
#         await message.answer("Введите комманду верно!")
#         return

#     await add_user(message.from_user.full_name, int(parts[1]))

#     await message.answer("Вы были зарегестрированны!")

# @router.message(Command("users"))
# async def users(message: Message):
#     all_users = await get_users()

#     if not all_users:
#         await message.answer("В базе нет пользователей")
#         return
    
#     text = "Пользователи в базе\nИМЯ | ВОЗРАСТ|\n\n"
#     for full_name, age in all_users:
#         text += f"| <code>{full_name}</code> | <code>{age}</code> |\n"

#     await message.answer(text, parse_mode="HTML")


# ---- api request and server accesabilty test

# async def get_product(product_id):
#     url = f"https://fakestoreapi.com/products/{product_id}"
#     async with aiohttp.ClientSession() as session:
#         async with session.get(url) as resp:
#             if resp.status == 404:
#                 return None

#             data = await resp.json() 
#             return data

# # ---- end of api request and server accesability test

# @router.message(Command("start"))
# async def start(message: Message):
#     await message.answer(
#         "Привет Я простой бот магазин\nВведите комманду: /product ID\n\nПример: <b>/product 1</b>",
#         parse_mode="HTML"
#     )

# @router.message(Command("product"))
# async def get_product_cmd(message: Message):
#     parts = message.text.strip().split(' ')

#     if len(parts) != 2:
#         await message.answer("Используйте: /product 1\n(1 как айди товара)")
#         return
    
#     product_id = parts[1]
#     if not product_id.isdigit():
#         await message.answer("Айди товара должно быть числом")
#         return
    
#     await message.answer(f'ищу товар с id {product_id}...')

#     try:
#         product = await get_product(int(product_id))
#     except Exception:
#         await message.answer('Не удалось обратится к серверу')
#         return
#     if product is None:
#         await message.answer("Такого товара несуществует")
#         return
#     title = product.get("title", "Без названия")
#     price = product.get("price", "-")
#     desc = product.get("description", "Без описания")
#     category = product.get("category", "Без категории")
#     image = product.get("image")

#     text = (
#         f"<b>{title}</b>\n\n"
#         f"Категория : <i>{category}</i>\n"
#         f"Цена: <b>{price}</b>\n"
#         f"{desc}"
#     )

#     photo = FSInputFile("files/no_image_aviable.png")
#     await message.answer_photo(photo=photo, caption=text, parse_mode="HTML")

    # telegram doesn't allow image parsing from external api so no image bruh
    # if image:
    #     await message.answer_photo(photo=image, caption=text, parse_mode="html")
    # else:
    #     await message.answer(text, parse_mode="HTML")

# if not os.path.exists('downloads'):
#     os.makedirs('downloads', exist_ok=True)

# def build_filename(message: Message, original_name: str) -> str:
    
#     user = message.from_user
#     username = user.username or "no_username"
#     return f"by_ user_name: @{username} tg_id: {user.id} file_name: {original_name}"


# ! animation(gifs) proccesing

# @router.message(F.animation) 
# async def process_animation(message: Message, bot: Bot):
#     anim = message.animation
#     file_id = anim.file_id

#     await message.answer("Подождите пока ваше animation обработается")
#     await message.answer(
#         f"Вы отправили animation!\nanimation ID: <code>{file_id}</code>",
#         parse_mode="HTML"
#     )
#     await message.answer_animation(file_id, caption="Вот ваше animation!")

#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     # Animation has an optional file_name — fall back to .gif if missing
#     original_name = anim.file_name or f"{anim.file_unique_id}.gif"
#     file_name = build_filename(message, original_name)
#     local_path = f'downloads/{file_name}'

#     await bot.download_file(file_path=file_path, destination=local_path)
#     await message.answer('Файл успешно скачан!')


# ! video proccesing

# @router.message(F.video)
# async def process_video(message: Message, bot: Bot):
#     video = message.video
#     file_id = video.file_id
#     duration = video.duration

#     await message.answer("Подождите пока ваше видео обработается")
#     await message.answer(
#         f"Вы отправили видео!\nID видео: <code>{file_id}</code>\nДлительность видео: <code>{duration}</code>",
#         parse_mode="HTML"
#     )
#     await message.answer_video(file_id, caption="Вот ваше видео!")

#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     # Video also has an optional file_name — fall back to .mp4 if missing
#     original_name = video.file_name or f"{video.file_unique_id}.mp4"
#     file_name = build_filename(message, original_name)
#     local_path = f'downloads/{file_name}'

#     await bot.download_file(file_path=file_path, destination=local_path)
#     await message.answer('Файл успешно скачан!')


# ! photo proccesing

# @router.message(F.photo)
# async def process_photo(message: Message, bot: Bot):
#     photo = message.photo[-1]
#     file_id = photo.file_id

#     await message.answer("Подождите пока ваша картинка обработается")
#     await message.answer(
#         f"Вы отправили картинку!\nID картинки: <code>{file_id}</code>",
#         parse_mode="HTML"
#     )
#     await message.answer_photo(file_id, caption="Вот ваша картинка!")

#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     # PhotoSize never has file_name — always build one
#     original_name = f"{photo.file_unique_id}.jpg"
#     file_name = build_filename(message, original_name)
#     local_path = f'downloads/{file_name}'

#     await bot.download_file(file_path=file_path, destination=local_path)
#     await message.answer('Файл успешно скачан!')


# ! document(every other file) proccesing

# @router.message(F.document)
# async def process_document(message: Message, bot: Bot):
#     doc = message.document
#     file_id = doc.file_id

#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     original_name = doc.file_name or f"{doc.file_unique_id}"
#     file_name = build_filename(message, original_name)
#     local_path = f'downloads/{file_name}'

#     await bot.download_file(file_path=file_path, destination=local_path)
#     await message.answer('Файл успешно скачан!')

# @router.message(Command("file"))
# async def send_file(message: Message):
#     file = FSInputFile('files/example.txt')

#     await message.answer_document(file)


# ! registration form

# @router.message(Command("start"))
# async def start(message: Message, state: FSMContext):
#     await message.answer("Давайте начнем заполнять анкету\nСперва введите ваше имя:")
#     await state.set_state(Form.name)


# @router.message(Command("cancel"))
# async def cancel_form(message: Message, state: FSMContext):
#     await state.clear()
#     await message.answer("Выполнение анкеты отклонено")


# @router.message(Form.name, F.text)
# async def procces_name(message: Message, state: FSMContext):
#     name_message = message.text
#     if name_message.isdigit() or len(name_message) < 3 or len(name_message) > 20:
#         await message.answer("Имя некорректно") 
#         return
    

#     await state.update_data(name=message.text)
#     await message.answer("Отлично!\nТеперь введите ваш возраст:")
#     await state.set_state(Form.age)


# @router.message(Form.age, F.text)
# async def procces_age(message: Message, state: FSMContext):
#     if not message.text.isdigit():
#         await message.answer("Возраст должен быть числом")
#         return
#     if int(message.text) < 12 or int(message.text) > 115:
#         await message.answer("Неправильный возраст")
#         return
#     await state.update_data(age=int(message.text))
#     await message.answer("Отлично!\nТеперь введите ваш email: ")
#     await state.set_state(Form.email)


# @router.message(Form.email, F.text)
# async def procces_email(message: Message, state: FSMContext):
#     email_text = message.text
#     if email_text.isdigit():
#         await message.answer("Данные введены некорректно!")
#         return
#     if "@" not in email_text or "." not in email_text:
#         await message.answer("Некорректный email!")
#         return

#     await state.update_data(email=email_text)

#     data = await state.get_data()
#     name = data["name"]
#     age = data["age"]
#     email = data["email"]
#     await message.answer(f"Анкета готова!\nИмя: {name}\nВозраст: {age}\nEmail: {email}")
#     await state.clear()

