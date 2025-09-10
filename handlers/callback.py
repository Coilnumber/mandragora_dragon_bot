from pickletools import bytes_types
from tkinter import Image
from aiogram.filters.callback_data import CallbackData

import asyncio
from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile, InlineKeyboardMarkup, InlineKeyboardButton, InputFile

router = Router()

user_data = {}

total_cards = 4
user_progress = {}

questions = [
    {
        "text": "1️⃣ Что ты испытываешь чаще всего, когда открываешь глаза утром?",
        "answers": {
            "fire": "Стремление действовать и создавать 🔥",
            "wind": "Любопытство и желание учиться 🌬",
            "ground": "Покой и стабильность 🌱",
            "water": "Эмоции и интуицию 💧"
        }
    },
    {
        "text": "2️⃣ Что для тебя важнее всего в жизни прямо сейчас?",
        "answers": {
            "fire": "Сила и достижение целей 💪",
            "wind": "Свобода мыслей и творчество 🎨",
            "ground": "Гармония и здоровье 🏡",
            "water": "Любовь и эмоции ❤️"
        }
    },
    {
        "text": "3️⃣ Как ты реагируешь на трудности?",
        "answers": {
            "fire": "Нападаю и преодолеваю препятствия ⚔️",
            "wind": "Ищу знания и новые способы решения 🧠",
            "ground": "Держусь твёрдо, не теряю равновесия 🪨",
            "water": "Слушаю себя и доверяю потоку событий 🌊"
        }
    },
    {
        "text": "4️⃣ Если закрыть глаза и почувствовать энергию внутри себя, что ощущается сильнее?",
        "answers": {
            "fire": "Пламя желания и воли 🔥",
            "wind": "Поток идей и мыслей 🌪",
            "ground": "Корни и опора 🌳",
            "water": "Течение эмоций 💧"
        }
    },
    {
        "text": "5️⃣ Какая цель кажется тебе самой привлекательной сейчас?",
        "answers": {
            "fire": "Стать мастером действий и силы 💪",
            "wind": "Познать истину и расширить сознание 🧠",
            "ground": "Создать стабильность и гармонию 🏡",
            "water": "Любить, чувствовать и вдохновлять ❤️"
        }
    }
]



def keyboard_for_card(card_number:int):
    if card_number < total_cards:
        buttons = [InlineKeyboardButton(text="▶️ Далее>", callback_data=f"card_{card_number+1}")]
    else:
        buttons = [InlineKeyboardButton(text="✅ Я запомнил, давай дальше", callback_data="remembered")]
    return InlineKeyboardMarkup(inline_keyboard=[buttons])


def get_card_content(card_number:int):
    photos ={
        1 : "media/photo/1_1.png",
        2 : "media/photo/2.jpg",
        3 : "media/photo/3_2.jpg",
        4 : "media/photo/kun.jpg",
    }

    captions = {
        1:"<b>Я — Вечный Дух Дракона 🐉</b>\n"
            "<b>Слияние Огня, Воздуха, Земли и Воды.</b>\n"
            "<b>Я был прежде, чем мир познал себя, спал у источника Вечности 🔥🌪🌊🌱</b>\n"
            "\n"
            "<i>В Поднебесной мудрецы почитают меня как властителя гармонии потоков Вселенной 🌊🌪🌱.</i>\n"
            "<i>В далеких землях Европы я — хранитель сокровищ, испытание для героев и рыцарей ⚔🛡.</i>\n"
            "<i>Мой образ живёт в древних сказаниях и легендах, в фантастических фильмах и книгах 🎬</i>\n"
            "\n"
            "<b>Я олицетворяю:</b>\n"
            "🔥 <b>Несокрушимую силу, мощь и волю</b>\n"
            "🛡 <b>Защиту, верность и доблесть</b>\n"
            "✨ <b>Мудрость и сакральные тайны стихий</b>\n"
            "🎨 <b>Вдохновение для тех, кто ищет красоту, истину и силу</b>\n"
            "\n"
            "<i>Я видел строительство и падение Империй, сквозь века читаю сердца.</i>\n"
            "<i>Встань под моё крыло — и я научу тебя слышать дыхание этого мира.</i>"
        ,
        2:  "🔥 <b>Искатель, стань Великим!</b>\n"
            "<i>Ты на пороге обретения безграничной мудрости и силы! 🐉</i>\n"
            "\n"
            "💫 <i>С давних времён я меняю свой облик, прихожу к избранным, как наставник и покровитель волшебников и колдунов.</i>\n"
            "\n"
            "<b>Ну что ж, начнём!</b>\n"
            "<i>Всё рождается от источника — женская энергия и сила питают мироздание.</i>\n"
            "\n"
            "🌱 <b>Энергия Земли</b> — опора, здоровье, плодородие.\n"
            "<i>Закрой глаза, почувствуй плотность этого мира, собери эту энергию внизу живота.</i>\n"
            "<i>Земля учит стоять твёрдо, черпать из мира ресурсы, быть сильным.</i>\n"
            "\n"
            "💧 <b>Энергия Воды</b> — поток чувств и эмоций, интуиция, любовь.\n"
            "<i>Закрой глаза — подними энергию выше, почувствуй тепло и гармонию.</i>\n"
            "<i>Вода учит течь с миром, чувствовать и извлекать мудрость.</i>\n"
            "\n"
            "<b>Не останавливайся, ибо только искренне готовые обретут Величие ✨</b>\n"
            "\n"
            "<i>А если хочешь научиться настоящей магии и встать на путь — приходи на курсы <b> <a href=\"https://t.me/calipso999\">КАЛИПСО</a></b></i>"
        ,
        3: "🌟 <b>Слушай меня внимательно, Искатель!</b>\n"
            "\n"
            "<i>Когда Земля и Вода стали твоей опорой, я открою тебе мощь мужских стихий — путь к величию Духа:</i>\n"
            "\n"
            "🔥 <b>Энергия Огня</b> — желание, воля, страсть к жизни.\n"
            "<i>Закрой глаза и ощути жар твоего сердца, усиливай его пламя и согревай этот мир теплом.</i>\n"
            "<i>Ведь любовь преодолевает любые преграды.</i>\n"
            "\n"
            "🌬 <b>Энергия Воздуха</b> — твой интеллект, свобода, сила речи.\n"
            "<i>Закрой глаза и подними энергию в область головы — ощути безграничность своих мыслей.</i>\n"
            "<i>Воздух учит тебя осознавать этот мир, видеть истину, двигаться в потоке знаний.</i>\n"
            "\n"
            "✨ <i>А теперь соедини все стихии и почувствуй, как древний Змей внутри тебя пробуждается!</i>\n"
            "<i>Он ползёт по твоей спине, возвышается над головой — расправляет крылья!</i>\n"
            "\n"
            "<b>Это Дух — вершина стихий, рождение дракона!</b>\n"
            "<i>Теперь тебе доступна гармония этого мира!</i>\n"
            "\n"
            "🔥 <b>Если хочешь большего — записывайся и приходи на <b> <a href=\"https://t.me/mandragoracafe\">МИСТЕРИИ ДРАКОНА</a> </b> в Мандрагору</b>\n"
            "<i>— так твои крылья обретут мощь и силу для полёта!</i>"
        ,
        4: "✨ <b>Искатель</b>, пробудился Дракон внутри тебя — это <i>Кундалини</i>.\n\n" +
            "🐉 Свёрнутая у основания позвоночника, она ждёт твоего внимания, чтобы подняться и озарить каждую грань твоей природы.\n\n" +
            "🔥 Пробуждённая <i>Кундалини</i> — это огонь души, свобода разума и несокрушимый дух.\n\n" +
            "🌌 <b>Твой путь</b> — управлять этой силой, направляя её на созидание, любовь и гармонию.\n\n" +
            "💫 <b>Встань под моё крыло</b>, и я научу тебя сделать Дракона союзником навсегда.\n\n" +
            "🔗 Испей <b><i>Божественный коктейль Юпитера со скидкой 10%</i> </b> и узнай, какая стихия станет твоей силой."

    }
    return photos[card_number], captions[card_number]

@router.callback_query(F.data == "start")
async def next_handler(callback: CallbackQuery):
    await callback.message.answer("<b>🔥 Прекрасно, путник!</b>\n\n"
                                        "Ты вступил в мой мир и познакомился со мной — <b>Драконом Мандрагоры</b> 🐉\n\n"
                                        "💫 <i>Твой путь начинается здесь:</i> овладеть силами стихий: земля 🌱, вода 💧, огонь 🔥, воздух 🌬 и дух ✨.\n\n"
                                        "Через медитации, ритуалы и обучение ты сможешь соединиться с моей энергией.\n"
                                        "Только <i>смелые и достойные</i> обретут силу, богатство и мудрость.\n\n"
                                        "<b>Да начнётся твой героический Путь!</b>"
,
                                  parse_mode="html")
    await callback.answer()
    await asyncio.sleep(7)

    card_number = 1
    photo_path, caption = get_card_content(card_number)
    photo = FSInputFile(photo_path)
    keyboard = keyboard_for_card(card_number)
    await callback.message.answer_photo(photo, caption=caption, parse_mode="html", reply_markup=keyboard)

@router.callback_query(F.data.startswith("card_"))
async def show_card(callback: CallbackQuery):
    card_number = int(callback.data.split("_")[1])
    photo_path, caption = get_card_content(card_number)
    photo = FSInputFile(photo_path)
    await callback.message.answer_photo(photo, caption=caption, parse_mode="HTML", reply_markup=keyboard_for_card(card_number))

@router.callback_query(F.data == "remembered")
async def remembered_handler(callback: CallbackQuery):
    final_photo = FSInputFile("media/photo/fi.png")
    caption = (
        "✨ <b>Теперь ты готов сделать шаг вперёд...</b>\n"
        "<i>И узнать, какая стихия ближе тебе прямо сейчас?</i> 🌊🔥🌿🌬️"
    )
    ready_button = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Я готов!", callback_data='ready')]]
    )
    await callback.message.answer_photo(
        photo=final_photo,
        caption=caption,
        parse_mode="HTML",
        reply_markup=ready_button
    )
    await callback.answer()


class AnswerCallback(CallbackData, prefix="answer"):
    question_index: int
    key: str


@router.callback_query(F.data == "ready")
async def start_questions(callback: CallbackQuery):
    user_progress[callback.from_user.id] = 0  # индекс текущего вопроса
    user_data[callback.from_user.id] = {}  # ответы пользователя
    await send_question(callback.from_user.id, callback.message)


async def send_question(user_id: int, message):
    q_index = user_progress[user_id]
    question = questions[q_index]

    buttons = [
        InlineKeyboardButton(text=text, callback_data=f"answer_{q_index}_{key}")
        for key, text in question["answers"].items()
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[b] for b in buttons])

    await message.answer(
        f"{question['text']}",
        reply_markup=keyboard,
        parse_mode="HTML"
    )


@router.callback_query(F.data.startswith("answer_"))
async def handle_answer(callback: CallbackQuery):
    # Распаковываем данные из callback_data
    _, q_index, key = callback.data.split("_")
    q_index = int(q_index)

    # Сохраняем ответ пользователя
    user_data[callback.from_user.id][q_index] = key

    # Проверяем, есть ли следующий вопрос
    if q_index + 1 < len(questions):
        user_progress[callback.from_user.id] = q_index + 1
        await send_question(callback.from_user.id, callback.message)
    else:
        # Все вопросы пройдены
        await callback.message.answer(
            "✅ Отлично! Ты ответил на все вопросы.\n"
            "Теперь можно определить, какая стихия тебе ближе и направить твою энергию."
        )
        # Можно вызвать функцию подсчёта или выбора стихии
        await show_result(callback.from_user.id, callback.message)

    await callback.answer()


# 1️⃣ Функция: показать результат и описание стихии
async def show_result(user_id: int, message):
    answers = user_data[user_id]
    counts = {"fire": 0, "wind": 0, "ground": 0, "water": 0}
    for ans in answers.values():
        if ans in counts:
            counts[ans] += 1

    main_element = max(counts, key=counts.get)

    captions = {
        "fire": "🔥 <b>Путь мага Огня — не для малодушных.</b> Эти сильные и смелые маги редко смиряются с неудачами, они настоящие бунтовщики среди других стихийных магов.\n\n"
                "💪 <b>Маги Огня обладают невероятной жаждой жизни</b> и необычайно общительны.\n"
                "🌟 Каждый маг Огня <b>уникален</b>.\n\n"
                "<b>Ты будешь сиять.</b>\n\n"
                "🔥 И если хочешь раскрыть себя в полную силу — приходи на консультацию к "
                "<b><a href='https://t.me/calipso999'>маме Мандрагоры</a></b>",

        "wind": "🌬️ <b>Путь мага Воздуха — это постоянное умственное возбуждение.</b>\n"
                "💡 Маг Воздуха любознателен, энергичен и <b>вдохновляет других</b>.\n\n"
                "👻 Специализация — духи, путешествия, творчество, сны.\n\n"
                "🌬️ И если хочешь раскрыть себя — приходи на консультацию к "
                "<b><a href='https://t.me/calipso999'>маме Мандрагоры</a></b>",

        "ground": "🌱 <b>Путь мага Земли ближе всего к зеленой магии.</b>\n"
                  "🛠 Любовь к растениям, народной магии и защите.\n\n"
                  "<b>Специализация:</b> защита, плодородие, процветание.\n\n"
                  "🌱 И если хочешь раскрыть себя — приходи на консультацию к "
                  "<b><a href='https://t.me/calipso999'>маме Мандрагоры</a></b>",

        "water": "💧 <b>Путь мага Воды — отражение, эмоции, интуиция.</b>\n"
                 "🌊 Маг Воды понимает последствия своих действий, <b>специализация — исцеление, энергия, красота</b>.\n\n"
                 "💧 И если хочешь раскрыть себя — приходи на консультацию к "
                 "<b><a href='https://t.me/calipso999'>маме Мандрагоры</a></b>"
    }

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Я понял. Идём дальше, Дракон!", callback_data='choose')]
    ])

    await message.answer(
        captions[main_element],
        parse_mode="HTML",
        reply_markup=keyboard
    )


# 2️⃣ Функция: предложить выбрать путь стихии через клавиатуру
@router.callback_query(lambda c: c.data == 'choose')
async def offer_element_choice(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🕯️🟧 Путь Огня", callback_data='start_fire')],
        [InlineKeyboardButton(text="🕯️🟩 Путь Земли", callback_data='start_ground')],
        [InlineKeyboardButton(text="🕯️⬜ Путь Воздуха", callback_data='start_wind')],
        [InlineKeyboardButton(text="🕯️🟦 Путь Воды", callback_data='start_water')]
    ])
    await callback.message.answer(
        "✨ Теперь ты готов выбрать путь стихии. Выбери свечу соответствующую силе, которую хочешь обрести:",
        parse_mode="HTML",
        reply_markup=keyboard
    )
    await callback.answer() 



@router.callback_query(lambda c: c.data == 'start_fire')
async def process_fire(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fire.jpg")
    await callback.message.answer_photo(
        photo=photo,
        caption=(
            "🔥 <b>Искатель, ты избрал путь Огня!</b>\n\n"
            "<i>Моё главное оружие во все времена...</i>\n"
            "<b>Огонь</b> несёт <i>смелость</i>, <i>свет</i> и <i>решимость</i>! 💪\n"
            "Тепло, использованное с умом, — <b>согревает жизнь</b> ☀️\n\n"
            "⚠️ <i>Но будь осторожен:</i> если ты отступишь перед трансформацией…\n"
            "Огонь внутри тебя может стать опасным — <b>без контроля он сжигает до тла</b>. 🔥\n\n"
            "🕯️ Итак, перед тобой <b>свеча стихии</b> и <b>магический пергамент</b>.\n"
            "Закрой глаза, сосредоточься и <i>подумай о своих желаниях...</i>\n"
            "Не спеши — исследуй себя глубже, и будь с собой честен.\n\n"
            "<b>Иди дальше только тогда, когда будешь готов.</b>"
        ),
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(
                    text="🐉 Дракон, я услышал себя и готов к следующему шагу!",
                    callback_data="1_fire"
                )]
            ]
        )
    )


@router.callback_query(lambda c: c.data == '1_fire')
async def process_fire1(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fire1.png")
    await callback.message.answer_photo(photo=photo,
                                        caption="🕯️ <b>Теперь зажги свечу на твоем алтаре</b> и пока она горит, напиши свое желание на пергаменте.\n\n"
                                                "✨ Используй <b>МАГИЮ СЛОВА</b>, не нарушай баланс Вселенной — желай только добра.\n\n"
                                                "💫 Пусть на твоем пергаменте будут только <i>положительные слова</i> и формулировки.\n"
                                                "Пиши в настоящем времени, как будто желаемое уже произошло.\n\n"
                                                "🌟 Когда почувствуешь, что желание окончательно и целостно, сфокусируйся на этой простоте и лёгкости.\n\n"
                                                "👁️ Смотри на свечу и становись новым.\n\n"
                                                "🔥 <b>Огонь поможет.</b>\n"
                                                "Теперь он на твоей стороне.\n\n"
                                                "🗝️ Когда почувствуешь, что магия свершилась и ритуал завершён, опусти своё желание в сундук.\n"
                                                "Я перенесу его в поднебесную канцелярию, в мир Богов.\n"
                                                "<b>Там оно будет взвешено на весах, и его сила обязательно исполнится.</b>"


                                        , parse_mode="HTML",
                                        reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="Ритуал завершён, Дракон 🙏",
                                                    callback_data="fin_fire"
                                                )]
                                            ]
                                        )
                                        )

@router.callback_query(lambda c: c.data == 'fin_fire')
async def process_fire2(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fire2.jpeg")
    await callback.message.answer_photo(photo=photo,
                                        caption="✨ <b>Ритуал завершён</b>\n\n"
"Твоё послание будет преподнесено как дар дракону…\n"
"Об этом читай здесь <b> <a href=\"https://t.me/mandragoracafe\">МИСТЕРИИ ДРАКОНА В МАНДРАГОРЕ</a> </b>\n\n"
"🌟 Помни, что ты сделал самый первый шаг к совершенству на этом пути.\n"
"Теперь действуй дальше и следуй указаниям.\n\n"
"💫 Важный этап прохождения пути — <b>манифестация своих желаний</b>.\n"
"Поэтому сделай фотографию горящей свечи своего намерения и выложи её в историю и отметь нас: "
"<a href='https://www.instagram.com/mandragora.spb/'>@mandragora.spb</a> \n\n"
"🕯️ Да будет так!",
                                        parse_mode="HTML")



# Фильтр для кнопки "Земля"
@router.callback_query(lambda c: c.data == 'start_ground')
async def process_ground(callback:CallbackQuery):
    photo = FSInputFile("media/photo/ground.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "Искатель, ты избрал <b>путь Земли</b>! 🌱\n\n"
                                            "Мудрое, взвешенное решение. Земля даёт корни, опору и стабильность.\n"
                                            "Обратись к своим истокам и роду, чтобы стоять твёрдо и уверенно.\n\n"
                                            "⏳ <b>Земля</b> учит терпению: семена должны взойти, плоды — созреть.\n"
                                            "Она хранит время и превращает усилия в результат.\n\n"
                                            "Перед началом убедись, что рядом с тобой есть 🕯️ <b>свеча намерения</b>,\n"
                                            "а также перо и пергамент для записи.\n"
                                            "Если чего-то не хватает — спроси у проводников или официантов.\n\n"
                                            "Сейчас заземлись, почувствуй прочность под ногами.\n"
                                            "Представь, как в тебе пробуждается желание — словно семя, готовое быть посаженным в плодородную почву."
                                        )

                                        ,
                                        parse_mode="HTML",
                                        reply_markup = InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="🐉 Дракон, я услышал себя и готов к следующему шагу!",
                                                    callback_data="1_ground"
                                                )]
                                            ]
                                        )
                                        )

@router.callback_query(lambda c: c.data == '1_ground')
async def process_ground1(callback: CallbackQuery):
    photo = FSInputFile("media/photo/1_ground.jpeg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "🕯️ <b>Когда почувствуешь готовность</b> — зажги свечу на своём алтаре.\n"
                                            "Перед тобой руна и пергамент.\n\n"
                                            "✨ Напиши своё желание так, словно оно уже сбылось.\n"
                                            "Используй МАГИЮ СЛОВА — пиши только доброе и в настоящем времени.\n\n"
                                            "Закрой глаза и представь, как твои слова становятся семенами,\n"
                                            "и ты кладёшь их в землю, где они получают питание и защиту.\n\n"
                                            "<b>Земля рядом с тобой.</b>\n"
                                            "🌱 Она принимает семена-желания и взращивает их в плоды.\n"
                                            "🏔 Её сила укрепляет твои намерения и поддерживает их рост.\n\n"
                                            "🗝️ Когда почувствуешь завершение ритуала — <b>опусти своё желание в сундук.</b>\n\n"
                                            "Так ты посадишь его в <b>Землю</b>, 🌱 и она взрастит твои слова в плоды, передав их в <b>мир Богов</b> для исполнения.\n"                   
                                        )

                                        , parse_mode="HTML",
                                        reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="Ритуал завершён, Дракон 🙏",
                                                    callback_data="fin_ground"
                                                )]
                                            ]
                                        )
                                        )

@router.callback_query(lambda c: c.data == 'fin_ground')
async def process_ground2(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fin_ground.jpeg")
    await callback.message.answer_photo(photo=photo,
                                        caption="✨ <b>Ритуал завершён</b>\n\n"
"Твоё послание будет преподнесено как дар дракону…\n"
"Об этом читай здесь <b> <a href=\"https://t.me/mandragoracafe\">МИСТЕРИИ ДРАКОНА В МАНДРАГОРЕ</a> </b>\n\n"
"🌟 Помни, что ты сделал самый первый шаг к совершенству на этом пути.\n"
"Теперь действуй дальше и следуй указаниям.\n\n"
"💫 Важный этап прохождения пути — <b>манифестация своих желаний</b>.\n"
"Поэтому сделай фотографию горящей свечи своего намерения и выложи её в историю и отметь нас: "
"<a href='https://www.instagram.com/mandragora.spb/'>@mandragora.spb</a> \n\n"
"🕯️ Да будет так!",
                                        parse_mode="HTML")





# Фильтр для кнопки "Ветер"
@router.callback_query(lambda c: c.data == 'start_wind')
async def process_wind(callback: CallbackQuery):
    photo = FSInputFile("media/photo/wind.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "🌬️ <b>Ты избрал путь Ветра</b> — лёгкий и свободный.\n\n"
                                            "Закрой глаза и почувствуй его дыхание вокруг себя...\n"
                                            "💨 Ветер играет с листьями, гладит лицо, наполняет грудь свежестью.\n\n"
                                            "✨ С каждым вдохом вбирай ясность, с каждым выдохом освобождайся от тяжести.\n"
                                            "Пусть мысли становятся воздушными, словно облака, и поднимаются выше.\n\n"
                                            "<b>Не спеши.</b>\n"
                                            "Внутри тебя постепенно рождается желание — чистое, простое, как поток воздуха.\n"
                                            "Ощути, как оно становится целостным и готовым проявиться."
                                        )
                                        ,

    reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="🐉 Дракон, я услышал себя и готов к следующему шагу!",
                                                    callback_data="1_wind"
                                                )]
                                            ]
                                        )
                                        ,parse_mode="HTML")


@router.callback_query(lambda c: c.data == '1_wind')
async def process_wind1(callback: CallbackQuery):
    photo = FSInputFile("media/photo/1_wind.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "🕯️ <b>Когда почувствуешь готовность</b> — зажги свечу стихии.\n"
                                            "Перед тобой руна и пергамент.\n\n"
                                            "✨ Напиши своё желание так, словно оно уже свершилось.\n"
                                            "Используй только светлые и ясные слова — Ветер любит лёгкость.\n\n"
                                            "Смотри на пламя свечи и воображай, как твои слова превращаются в перья,\n"
                                            "подхваченные воздушным потоком.\n\n"
                                            "<b>Ветер рядом с тобой.</b>\n"
                                            "💨 Он несёт твоё намерение в небесные высоты.\n"
                                            "🌪️ Его сила открывает путь и уносит желание к Богам.\n\n"
                                            "🗝️ Когда почувствуешь завершение ритуала — <b>опусти своё желание в сундук рядом.</b>\n\n"
                                            "Так ты отпустишь его <b>на Ветер</b>, 🌬️ и он унесёт его в <b>мир Богов</b>, где оно будет взвешено и исполнено.\n"
                                        )

                                        , parse_mode="HTML",
                                        reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="Ритуал завершён, Дракон 🙏",
                                                    callback_data="fin_wind"
                                                )]
                                            ]
                                        )
                                        )

@router.callback_query(lambda c: c.data == 'fin_wind')
async def process_wind2(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fin_wind.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "✨ <b>Ритуал завершён</b>\n\n"
                                            "Твоё послание будет преподнесено как дар Ветру…\n"
                                            "Об этом читай здесь <b><a href=\"https://t.me/mandragoracafe\">МИСТЕРИИ ДРАКОНА В МАНДРАГОРЕ</a></b>\n\n"
                                            "🌟 Помни, что ты сделал первый шаг к свободе и лёгкости на своём пути.\n"
                                            "Теперь действуй дальше и следуй указаниям.\n\n"
                                            "💫 Важный этап прохождения пути — <b>манифестация своих желаний</b>.\n"
                                            "Поэтому сделай фотографию горящей свечи своего намерения и отпусти её в поток ветра, "
                                            "а затем выложи в историю и отметь нас: "
                                            "<a href='https://www.instagram.com/mandragora.spb/'>@mandragora.spb</a>\n\n"
                                            "🕯️ Да будет так!"
                                        )
                                        ,
                                        parse_mode="HTML")




# Фильтр для кнопки "Вода"
@router.callback_query(lambda c: c.data == 'start_water')
async def process_water(callback: CallbackQuery):
    photo = FSInputFile("media/photo/water.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "Искатель, ты избрал <b>путь Воды</b>! 💧\n\n"
                                            "Закрой глаза и прислушайся к её течению…\n"
                                            "Ты слышишь, как капли падают, как река шепчет, как море зовёт?\n\n"
                                            "✨ <b>Вода</b> очищает, наполняет и ведёт.\n"
                                            "Она может быть мягкой и текучей, обходящей препятствия,\n"
                                            "а может быть мощной и разрушать стены.\n\n"
                                            "Перед началом убедись, что рядом с тобой есть 🕯️ <b>свеча стихии</b>,\n"
                                            "а также перо и пергамент для записи.\n"
                                            "Если чего-то не хватает — спроси у проводников или официантов.\n\n"
                                            "Позволь себе растворить сомнения, как соль в океане.\n"
                                            "Ощути, как внутри тебя рождается намерение — прозрачное, чистое, как источник.\n\n"
                                            "<b>Не торопись.</b> Пусть оно постепенно наполняется и становится целостным."
                                        )

                                        ,
                                                            parse_mode="HTML",
                                        reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="🐉 Дракон, я услышал себя и готов к следующему шагу!",
                                                    callback_data="1_water"
                                                )]
                                            ]
                                        )
                                        )


@router.callback_query(lambda c: c.data == '1_water')
async def process_water1(callback: CallbackQuery):
    photo = FSInputFile("media/photo/1_water.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "🕯️ <b>Когда почувствуешь готовность</b> — зажги свечу стихии.\n"
                                            "Перед тобой руна и пергамент.\n\n"
                                            "💧 Напиши своё желание так, словно оно уже свершилось.\n"
                                            "Пусть слова будут плавными, мягкими, но уверенными — как течение реки.\n\n"
                                            "Закрой глаза и представь, как твои слова превращаются в капли,\n"
                                            "собираются в ручей, становятся рекой и текут вперёд.\n\n"
                                            "<b>Вода рядом с тобой.</b>\n"
                                            "🌊 Она несёт твоё намерение сквозь время и расстояние.\n"
                                            "⚡ Её сила очищает путь и приводит желание туда, где оно исполнится.\n\n"
                                            "🗝️ Когда почувствуешь завершение ритуала — <b> опусти своё желание в сундук рядом.</b>\n\n"
                                            "Так ты отдашь его <b>Воде</b>, 💧 и она понесёт его своим течением в <b>мир Богов</b>, где оно будет услышано и исполнено.\n"
                                        )

                                        , parse_mode="HTML",
                                        reply_markup=InlineKeyboardMarkup(
                                            inline_keyboard=[
                                                [InlineKeyboardButton(
                                                    text="Ритуал завершён, Дракон 🙏",
                                                    callback_data="fin_water"
                                                )]
                                            ]
                                        )
                                        )

@router.callback_query(lambda c: c.data == 'fin_water')
async def process_water2(callback: CallbackQuery):
    photo = FSInputFile("media/photo/fin_water.jpg")
    await callback.message.answer_photo(photo=photo,
                                        caption=(
                                            "✨ <b>Ритуал завершён</b>\n\n"
                                            "Твоё послание будет преподнесено как дар Ветру…\n"
                                            "Об этом читай здесь <b><a href=\"https://t.me/mandragoracafe\">МИСТЕРИИ ДРАКОНА В МАНДРАГОРЕ</a></b>\n\n"
                                            "🌟 Помни, что ты сделал первый шаг к свободе и лёгкости на своём пути.\n"
                                            "Теперь действуй дальше и следуй указаниям.\n\n"
                                            "💫 Важный этап прохождения пути — <b>манифестация своих желаний</b>.\n"
                                            "Поэтому сделай фотографию горящей свечи своего намерения и отпусти её в поток ветра, "
                                            "а затем выложи в историю и отметь нас: "
                                            "<a href='https://www.instagram.com/mandragora.spb/'>@mandragora.spb</a>\n\n"
                                            "🕯️ Да будет так!"
                                        )

                                        ,
                                        parse_mode="HTML")

