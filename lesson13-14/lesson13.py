import matplotlib.pyplot as plt
import asyncio
from aiogram import Dispatcher, types, Bot
from aiogram.filters import Command
import io

BOT_TOKEN = "8328635946:AAFORumTCkafOxZuSbtzO_UKYS34KU4-alI"

user_data = {}

bot = Bot(token = BOT_TOKEN)
dp = Dispatcher()

class Plot():
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def createPlot(self,x,y):
        fig,ax = plt.subplots(figsize = (10,6))

        ax.plot(self.x, self.y, label = "Функция №1", marker = "a", linestyle = "-", linewidth = 2, color = "pink")

        ax.set_xlabel("Ось OX")
        ax.set_ylabel("Ось OY")
        ax.set_title("Задача №1: график функции в боте")
        ax.legend()
        ax.grid(True)

        buf = io.BytesIO()
        plt.savefig(buf, format = "png", dpi = 100, bbox_inches = "tight", facecolor = "blue")
        buf.seek(0)
        plt.close(fig)
        return buf


@dp.message(Command("start"))
async def start_command(message: types.Message):
    user_id = message.from_user.id
    if user_id in user_data:
        del user_data[user_id]

    await message.answer(
        "Привет! Я бот для построения графиков))\n" \
        "Отправь мне начальные значения в формате:\n" \
        "1,2,3,4,5"
    )
@dp.message()
async def handle_message(message: types.Message):
    user_id = message.from_user.id
    if message.text.startswich("/"):
        return

    try:
        parts = message.text.split("/")
        numbers = []
        for part in parts:
            number = float(part.strip())
            numbers.append(number)
        if user_id not in user_data:
            user_data[user_id] = {"x", numbers}

            await message.answer("Значения X записаны! Введите значения Y")
        elif "x" in user_data[user_id] and "y" not in user_data[user_id]:
            user_data[user_id] ["y"] = numbers

            x_data = user_data[user_id] ["x"]
            y_data = user_data[user_id] ["y"]

            plot = Plot(x_data, y_data)
            plot_buf = plot.createPlot()

            await message.answer_photo(
                photo = types.BufferdInputFiles(
                    plot_buf.getvalus(),
                    filename = "gragh.png",
                    capton = f"График функции успешно построен!)) X = {x_data}, Y = {y_data}")
                    )
            del user_data[user_id]
    except:
        print("Бот запущен ;)")

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())