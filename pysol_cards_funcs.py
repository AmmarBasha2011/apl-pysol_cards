"""مولّد تلقائياً — مكتبة pysol_cards لـ APL.

مكتبة pysol_cards للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysol_cards، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSOL_CARDS_FUNCS = {
    "بيسول_كاردس_جين_مولتي_كلي_جين_مولتي": "pysol_cards.gen_multi_cli.GenMulti",
    "بيسول_كاردس_جين_مولتي_كلي_جين_مولتي_بارس_كمد_سطر": "pysol_cards.gen_multi_cli.GenMultiParseCmdLine",
    "بيسول_كاردس_جين_مولتي_كلي_جين_مولتي_بارس_كمد_سطر_شغّل": "pysol_cards.gen_multi_cli.GenMultiParseCmdLine.run",
    "بيسول_كاردس_جين_مولتي_كلي_جين_مولتي_شغّل": "pysol_cards.gen_multi_cli.GenMulti.run",
    "بيسول_كاردس_جين_مولتي_كلي_ديلس_مدى": "pysol_cards.gen_multi_cli.DealsRange",
    "بيسول_كاردس_جين_مولتي_كلي_ديلس_مدى_شغّل": "pysol_cards.gen_multi_cli.DealsRange.run",
    "بيسول_كاردس_جين_مولتي_كلي_شلوميف_دويم_جين_ديلس": "pysol_cards.gen_multi_cli.ShlomifDwimGenDeals",
    "بيسول_كاردس_جين_مولتي_كلي_شلوميف_دويم_جين_ديلس_شغّل": "pysol_cards.gen_multi_cli.ShlomifDwimGenDeals.run",
    "بيسول_كاردس_ديل_جام_بورد": "pysol_cards.deal_game.Board",
    "بيسول_كاردس_ديل_جام_بورد_أضف": "pysol_cards.deal_game.Board.add",
    "بيسول_كاردس_ديل_جام_بورد_أضف_تالون": "pysol_cards.deal_game.Board.add_talon",
    "بيسول_كاردس_ديل_جام_بورد_أضف_سطر": "pysol_cards.deal_game.Board.add_line",
    "بيسول_كاردس_ديل_جام_بورد_أضف_فريسيل": "pysol_cards.deal_game.Board.add_freecell",
    "بيسول_كاردس_ديل_جام_بورد_اعكس_كولس": "pysol_cards.deal_game.Board.reverse_cols",
    "بيسول_كاردس_ديل_جام_بورد_برينت_فاونداتيونس": "pysol_cards.deal_game.Board.print_foundations",
    "بيسول_كاردس_ديل_جام_بورد_بوت_ينتو_فاوندس": "pysol_cards.deal_game.Board.put_into_founds",
    "بيسول_كاردس_ديل_جام_بورد_جين_أسطر": "pysol_cards.deal_game.Board.gen_lines",
    "بيسول_كاردس_ديل_جام_بورد_كالك_نص": "pysol_cards.deal_game.Board.calc_string",
    "بيسول_كاردس_ديل_جام_جام": "pysol_cards.deal_game.Game",
    "بيسول_كاردس_ديل_جام_جام_أضف": "pysol_cards.deal_game.Game.add",
    "بيسول_كاردس_ديل_جام_جام_أضف_فريسيل": "pysol_cards.deal_game.Game.add_freecell",
    "بيسول_كاردس_ديل_جام_جام_أضف_كل_إلى_تالون": "pysol_cards.deal_game.Game.add_all_to_talon",
    "بيسول_كاردس_ديل_جام_جام_أضف_يمبتي_فك": "pysol_cards.deal_game.Game.add_empty_fc",
    "بيسول_كاردس_ديل_جام_جام_التالي": "pysol_cards.deal_game.Game.next",
    "بيسول_كاردس_ديل_جام_جام_باكيرس_دوزين": "pysol_cards.deal_game.Game.bakers_dozen",
    "بيسول_كاردس_ديل_جام_جام_برينت_لياوت": "pysol_cards.deal_game.Game.print_layout",
    "بيسول_كاردس_ديل_جام_جام_بلاك_هول": "pysol_cards.deal_game.Game.black_hole",
    "بيسول_كاردس_ديل_جام_جام_بيليجويريد_كاستل": "pysol_cards.deal_game.Game.beleaguered_castle",
    "بيسول_كاردس_ديل_جام_جام_بيناري_ستار": "pysol_cards.deal_game.Game.binary_star",
    "بيسول_كاردس_ديل_جام_جام_جديد_كاردس": "pysol_cards.deal_game.Game.new_cards",
    "بيسول_كاردس_ديل_جام_جام_جلب_نوم_ديكس": "pysol_cards.deal_game.Game.get_num_decks",
    "بيسول_كاردس_ديل_جام_جام_جولف": "pysol_cards.deal_game.Game.golf",
    "بيسول_كاردس_ديل_جام_جام_جيبسي": "pysol_cards.deal_game.Game.gypsy",
    "بيسول_كاردس_ديل_جام_جام_دير_كاتز": "pysol_cards.deal_game.Game.der_katz",
    "بيسول_كاردس_ديل_جام_جام_ديل": "pysol_cards.deal_game.Game.deal",
    "بيسول_كاردس_ديل_جام_جام_سيكليكال_ديل": "pysol_cards.deal_game.Game.cyclical_deal",
    "بيسول_كاردس_ديل_جام_جام_سيمبل_سيمون": "pysol_cards.deal_game.Game.simple_simon",
    "بيسول_كاردس_ديل_جام_جام_سيهافين": "pysol_cards.deal_game.Game.seahaven",
    "بيسول_كاردس_ديل_جام_جام_فان": "pysol_cards.deal_game.Game.fan",
    "بيسول_كاردس_ديل_جام_جام_فريسيل": "pysol_cards.deal_game.Game.freecell",
    "بيسول_كاردس_ديل_جام_جام_كالك_ديل_نص": "pysol_cards.deal_game.Game.calc_deal_string",
    "بيسول_كاردس_ديل_جام_جام_كالك_لياوت_نص": "pysol_cards.deal_game.Game.calc_layout_string",
    "بيسول_كاردس_ديل_جام_جام_كل_ين_ا_رو": "pysol_cards.deal_game.Game.all_in_a_row",
    "بيسول_كاردس_ديل_جام_جام_كلونديك": "pysol_cards.deal_game.Game.klondike",
    "بيسول_كاردس_ديل_جام_جام_نو_مور_كاردس": "pysol_cards.deal_game.Game.no_more_cards",
    "بيسول_كاردس_ديل_جام_جام_هل_تو_ديكس": "pysol_cards.deal_game.Game.is_two_decks",
    "بيسول_كاردس_ديل_جام_جام_يوكون": "pysol_cards.deal_game.Game.yukon",
    "بيسول_كاردس_ديل_جام_كولومنس": "pysol_cards.deal_game.Columns",
    "بيسول_كاردس_ديل_جام_كولومنس_أضف": "pysol_cards.deal_game.Columns.add",
    "بيسول_كاردس_ديل_جام_كولومنس_ريف": "pysol_cards.deal_game.Columns.rev",
    "بيسول_كاردس_ديل_جام_يمبتي_كارد": "pysol_cards.deal_game.empty_card",
    "بيسول_كاردس_سينجل_ديل_ارجس_بارس_سينجل_ديل_ارجس_بارسير": "pysol_cards.single_deal_args_parse.SingleDealArgsParser",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31": "pysol_cards.random.LCRandom31",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_جيتستات": "pysol_cards.random.LCRandom31.getstate",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_راندينت": "pysol_cards.random.LCRandom31.randint",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_سيتستات": "pysol_cards.random.LCRandom31.setstate",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_ضبط_سيد": "pysol_cards.random.LCRandom31.setSeed",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_عشوائي": "pysol_cards.random.LCRandom31.random",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_نص": "pysol_cards.random.LCRandom31.str",
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_ينكريس_سيد": "pysol_cards.random.LCRandom31.increaseSeed",
    "بيسول_كاردس_عشوائي_LC_عشوائي_64": "pysol_cards.random.LCRandom64",
    "بيسول_كاردس_عشوائي_LC_عشوائي_64_عشوائي": "pysol_cards.random.LCRandom64.random",
    "بيسول_كاردس_عشوائي_MT_عشوائي": "pysol_cards.random.MTRandom",
    "بيسول_كاردس_عشوائي_MT_عشوائي_جيتستات": "pysol_cards.random.MTRandom.getstate",
    "بيسول_كاردس_عشوائي_MT_عشوائي_ريسيت": "pysol_cards.random.MTRandom.reset",
    "بيسول_كاردس_عشوائي_MT_عشوائي_سيتستات": "pysol_cards.random.MTRandom.setstate",
    "بيسول_كاردس_عشوائي_MT_عشوائي_ضبط_سيد": "pysol_cards.random.MTRandom.setSeed",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس": "pysol_cards.random_base.RandomBase",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_انسخ": "pysol_cards.random_base.RandomBase.copy",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_تشويك": "pysol_cards.random_base.RandomBase.choice",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_جلب_سيد_اس_نص": "pysol_cards.random_base.RandomBase.getSeedAsStr",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_جلب_سيد_نص": "pysol_cards.random_base.RandomBase.getSeedStr",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_جيتستات": "pysol_cards.random_base.RandomBase.getstate",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_راندرانج": "pysol_cards.random_base.RandomBase.randrange",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_راندينت": "pysol_cards.random_base.RandomBase.randint",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_ريسيت": "pysol_cards.random_base.RandomBase.reset",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_سيتستات": "pysol_cards.random_base.RandomBase.setstate",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_شوفل": "pysol_cards.random_base.RandomBase.shuffle",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_ضبط_سيد_اس_نص": "pysol_cards.random_base.RandomBase.setSeedAsStr",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_نص": "pysol_cards.random_base.RandomBase.str",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_ينكريس_سيد": "pysol_cards.random_base.RandomBase.increaseSeed",
    "بيسول_كاردس_عشوائي_بيسول_عشوائي": "pysol_cards.random.PysolRandom",
    "بيسول_كاردس_عشوائي_بيسول_عشوائي_ضبط_سيد": "pysol_cards.random.PysolRandom.setSeed",
    "بيسول_كاردس_عشوائي_شوفل": "pysol_cards.random.shuffle",
    "بيسول_كاردس_عشوائي_طابق_مس_ديل_بريفيكس": "pysol_cards.random.match_ms_deal_prefix",
    "بيسول_كاردس_عشوائي_عشوائي_صحيح_2_نص": "pysol_cards.random.random__int2str",
    "بيسول_كاردس_عشوائي_عشوائي_نص_2_صحيح": "pysol_cards.random.random__str2int",
    "بيسول_كاردس_كاردس_إنشاء_كاردس": "pysol_cards.cards.createCards",
    "بيسول_كاردس_كاردس_كارد": "pysol_cards.cards.Card",
    "بيسول_كاردس_كاردس_كارد_رينديرير": "pysol_cards.cards.CardRenderer",
    "بيسول_كاردس_كاردس_كارد_رينديرير_إلى_س": "pysol_cards.cards.CardRenderer.to_s",
    "بيسول_كاردس_كاردس_كارد_رينديرير_رانك_س": "pysol_cards.cards.CardRenderer.rank_s",
    "بيسول_كاردس_كاردس_كارد_رينديرير_ريندير_ل": "pysol_cards.cards.CardRenderer.render_l",
    "بيسول_كاردس_كاردس_كارد_رينديرير_فاوند_س": "pysol_cards.cards.CardRenderer.found_s",
    "بيسول_كاردس_كاردس_كارد_رينديرير_ل_كونكات": "pysol_cards.cards.CardRenderer.l_concat",
    "بيسول_كاردس_كاردس_كارد_سويت_س": "pysol_cards.cards.Card.suit_s",
    "بيسول_كاردس_كاردس_كارد_فليب": "pysol_cards.cards.Card.flip",
    "بيسول_كاردس_كاردس_كارد_هل_اك": "pysol_cards.cards.Card.is_ace",
    "بيسول_كاردس_كاردس_كارد_هل_كينج": "pysol_cards.cards.Card.is_king",
    "بيسول_كاردس_كاردس_مس_ريرانج": "pysol_cards.cards.ms_rearrange",
    "بيسول_كاردس_كوراب_إنشاء_جين": "pysol_cards.cwrap.create_gen",
    "بيسول_كاردس_يرورس_سوبكلاس_ريسبونسيبيليتي": "pysol_cards.errors.SubclassResponsibility",
}

PYSOL_CARDS_CONSTS = {
    "بيسول_كاردس_عشوائي_LC_عشوائي_31_MAX_SEED": "pysol_cards.random.LCRandom31.MAX_SEED",
    "بيسول_كاردس_عشوائي_LC_عشوائي_64_MAX_SEED": "pysol_cards.random.LCRandom64.MAX_SEED",
    "بيسول_كاردس_عشوائي_MS_LONG_BIT": "pysol_cards.random.MS_LONG_BIT",
    "بيسول_كاردس_عشوائي_MT_عشوائي_MAX_SEED": "pysol_cards.random.MTRandom.MAX_SEED",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_DEALS_MS": "pysol_cards.random_base.RandomBase.DEALS_MS",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_DEALS_PYSOL": "pysol_cards.random_base.RandomBase.DEALS_PYSOL",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_DEALS_بيسولفك": "pysol_cards.random_base.RandomBase.DEALS_PYSOLFC",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_MAX_SEED": "pysol_cards.random_base.RandomBase.MAX_SEED",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_وريجين_NEXT_GAME": "pysol_cards.random_base.RandomBase.ORIGIN_NEXT_GAME",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_وريجين_بريفيو": "pysol_cards.random_base.RandomBase.ORIGIN_PREVIEW",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_وريجين_سيليكتيد": "pysol_cards.random_base.RandomBase.ORIGIN_SELECTED",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_وريجين_عشوائي": "pysol_cards.random_base.RandomBase.ORIGIN_RANDOM",
    "بيسول_كاردس_عشوائي_أساس_عشوائي_أساس_وريجين_ونكنون": "pysol_cards.random_base.RandomBase.ORIGIN_UNKNOWN",
    "بيسول_كاردس_عشوائي_كوستوم_BIT": "pysol_cards.random.CUSTOM_BIT",
    "بيسول_كاردس_كاردس_كارد_ACE": "pysol_cards.cards.Card.ACE",
    "بيسول_كاردس_كاردس_كارد_KING": "pysol_cards.cards.Card.KING",
}

IMPORT_MODULES = ['pysol_cards', 'pysol_cards.cards', 'pysol_cards.cwrap', 'pysol_cards.deal_game', 'pysol_cards.errors', 'pysol_cards.gen_multi_cli', 'pysol_cards.random', 'pysol_cards.random_base', 'pysol_cards.single_deal_args_parse']
IMPORT_CHECK = r"(?<![\w.])(?:pysol_cards)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSOL_CARDS_HELP = [
    "# pysol_cards - مكتبة pysol_cards للغة APL",
]

_PYSOL_CARDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysol_cards_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSOL_CARDS_CONSTS:
        return PYSOL_CARDS_CONSTS[word]
    if word in PYSOL_CARDS_FUNCS:
        return PYSOL_CARDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSOL_CARDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSOL_CARDS_TOKEN.sub(_pysol_cards_replace, text)
