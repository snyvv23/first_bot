from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("help"))
async def hkkfff(msg: types.Message):
    await msg.answer("Qanday yordam kerak")
