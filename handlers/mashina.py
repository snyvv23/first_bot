from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("mashina"))
async def khllgf(msg: types.Message):
    await msg.answer("menda mashina bor!")