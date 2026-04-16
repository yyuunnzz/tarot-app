import streamlit as st
import random
from datetime import datetime
import time

st.set_page_config(
    page_title="🔮 阿卡西塔罗秘典", 
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 完整78张塔罗牌数据（22张大阿卡纳 + 56张小阿卡纳简化）
# 增加按问题类型的详细解读
TAROT_DECK = {
    # 大阿卡纳 - 灵魂之旅（带多维度解读）
    "0_愚人": {
        "name": "愚人 The Fool",
        "arcana": "大阿卡纳",
        "image": "🃏",
        "planet": "天王星",
        "zodiac": "水瓶座",
        "hebrew": "א Aleph",
        "element": "风",
        "upright": "纯粹的潜能，宇宙的原初能量，无畏的跃入未知，神圣的愚蠢，信任生命的流动，打破常规的勇气，新周期的零点时刻",
        "reversed": "盲目的冲动，逃避责任的逃避主义，危险的轻率，拒绝成长的彼得潘综合征，对现实的否认，未准备的跳跃",
        "spiritual": "灵魂渴望挣脱社会的枷锁，回归本真状态",
        "psychology": "本我(Id)的原始冲动，未分化的潜意识",
        "keywords": "开始 | 自由 | 冒险 | 纯真 | 潜能",
        # 分问题类型的详细解读
        "love_upright": "单身者可能遇到不按常理出牌的缘分，已有伴侣则关系进入新阶段。适合表白、求婚或开始同居。保持开放心态，不要过度计划，让关系自然流动。",
        "love_reversed": "承诺恐惧显现，或陷入不稳定的关系。区分冒险与鲁莽，避免一夜情或三角关系。若感情停滞，可能是你拒绝承担责任。",
        "career_upright": "新机会出现，可能是跨界、转行或创业。适合开始新项目、跳槽到更有创意的公司。信任直觉，即使看起来冒险也值得尝试。",
        "career_reversed": "缺乏准备就行动，频繁跳槽却无积累。避免裸辞或盲目创业。需要脚踏实地制定长期规划，而非仅凭热情行事。",
        "wealth_upright": "意外之财或新的收入来源，如副业、投资回报。适合尝试新的理财方式，但避免投机。关注长期潜力而非短期利益。",
        "wealth_reversed": "冲动消费、高风险投资或被骗。建立财务规划，避免借贷创业。财务混乱源于缺乏责任和计划。",
        "health_upright": "身体渴望新的运动方式（如舞蹈、攀岩）。尝试整体疗法、能量疗愈。注意脚踝和神经系统健康。",
        "health_reversed": "忽视身体信号，过度消耗导致免疫力下降。建立规律作息，避免极限运动受伤。",
        "general_upright": "你正站在全新周期的起点，宇宙邀请你带着信任和好奇跃入未知。这不是鲁莽，而是灵魂对成长的渴望。保持初学者的开放心态。",
        "general_reversed": "你可能在逃避责任，用'自由'作为恐惧的借口。或是盲目冲动，缺乏对后果的觉察。面对阴影才能成长。"
    },
    "I_魔术师": {
        "name": "魔术师 The Magician",
        "arcana": "大阿卡纳",
        "image": "🎩",
        "planet": "水星",
        "zodiac": "双子座/处女座",
        "hebrew": "ב Bet",
        "element": "风",
        "upright": "意志的聚焦，四元素的掌控，显化的艺术，意识的炼金术，将愿景转化为现实的桥梁，沟通的超能力，资源整合的大师",
        "reversed": "欺骗的幻术，力量的滥用，空洞的花言巧语，未实现的潜力，操控与诈欺，缺乏自律的分散能量",
        "spiritual": "你是宇宙意识的管道，拥有创造的工具",
        "psychology": "自我(Ego)的建构，理性意识的觉醒",
        "keywords": "创造 | 显化 | 意志 | 专注 | 沟通",
        "love_upright": "主动创造你想要的关系，沟通顺畅，魅力高涨。适合表白、求婚或关系升级。你有能力让关系如你所愿地发展。",
        "love_reversed": "沟通问题，或隐藏真实意图。关系中的权力游戏，一方在操控另一方。也可能表示缺乏自信而不敢追求。",
        "career_upright": "项目启动的最佳时机，技能被认可，可能有晋升或新机会。适合谈判、演讲、销售。整合资源达成目标。",
        "career_reversed": "技能不被认可，项目受阻。检查是否目标分散，缺乏专注。避免欺骗客户或同事，诚信受损。",
        "wealth_upright": "通过技能变现（副业、咨询费），或发现新的收入渠道。主动争取加薪而非等待。投资信息灵通时获利。",
        "wealth_reversed": "错失机会，或被虚假承诺欺骗。避免庞氏骗局、传销。谨慎签约，检查条款细节。",
        "health_upright": "身心连接强大，通过正念、自我暗示加速疗愈。尝试自我疗愈技术。注意手臂、肺部和神经系统。",
        "health_reversed": "身心失调，焦虑影响身体（如胃溃疡、偏头痛）。需要 grounding 练习，避免过度用脑导致失眠。",
        "general_upright": "你拥有实现目标的所有资源（土、水、火、风），关键是专注意志。想法正在快速显化为现实，保持清晰意图。",
        "general_reversed": "能力未发挥，陷入自我怀疑。也可能是操纵他人，缺乏诚信。回归服务初心，而非滥用灵性能力。"
    },
    "II_女祭司": {
        "name": "女祭司 The High Priestess",
        "arcana": "大阿卡纳",
        "image": "🌙",
        "planet": "月亮",
        "zodiac": "巨蟹座",
        "hebrew": "ג Gimel",
        "element": "水",
        "upright": "潜意识的深海，直觉的神谕，未被言说的真理，月亮周期的智慧，内在视觉的开启，神秘知识的守护者，阴性能量的圣杯",
        "reversed": "直觉的阻塞，秘密的泄露，情绪的淹没，拒绝倾听内在声音，表面的理性主义，失去与月亮的连接",
        "spiritual": "通往集体无意识的门户，梦境是灵魂的信使",
        "psychology": "阿尼玛(Anima)的原型，女性潜意识的力量",
        "keywords": "直觉 | 神秘 | 潜意识 | 智慧 | 周期",
        "love_upright": "灵魂层面的连接，超越言语的默契。可能遇到神秘、敏感的伴侣。适合精神恋爱，或关系需要空间和独处时间。",
        "love_reversed": "沟通障碍，隐藏真实感受，情感疏离。也可能表示秘密恋情暴露，或过度情绪化让关系窒息。",
        "career_upright": "研究、分析或幕后工作有利。信任直觉的决策，如投资预感、人事判断。适合心理咨询、研究工作。",
        "career_reversed": "信息不足就决策，忽视警告信号。可能因过于敏感而与同事冲突。需要更多数据支持，而非仅凭直觉。",
        "wealth_upright": "隐藏的资源（遗忘的存款、未领取的奖金）或未被注意的机会。适合稳健储蓄，避免高风险。",
        "wealth_reversed": "财务秘密暴露（如隐藏债务），或被隐藏费用困扰。彻底审查账目，避免税务问题。",
        "health_upright": "女性周期、荷尔蒙或情绪健康需要关注。倾听身体的智慧，尝试中医、针灸、月亮周期调理。",
        "health_reversed": "忽视身体信号（如慢性疼痛），或荷尔蒙失调。寻求专业检查，避免自我诊断失误。",
        "general_upright": "答案在你之内，而非外界。梦境、直觉和同步性正在给你讯息。保持静默和观察，记录梦境。",
        "general_reversed": "忽视直觉，过度依赖逻辑。或陷入秘密和隐瞒。灵性逃避，或直觉混乱导致焦虑。"
    },
    "III_皇后": {
        "name": "皇后 The Empress",
        "arcana": "大阿卡纳",
        "image": "👑",
        "planet": "金星",
        "zodiac": "金牛座/天秤座",
        "hebrew": "ד Dalet",
        "element": "土",
        "upright": "丰饶女神的恩典，感官的盛宴，创造力的孕育，大地母亲的拥抱，美的显化，关系的和谐，自然的疗愈力量",
        "reversed": "创造力的阻塞，过度依赖，母性的阴影，物质的贪婪，关系的窒息，与自然的断裂，不孕的恐惧",
        "spiritual": "神圣阴性能量的显化，通过美与爱服务世界",
        "psychology": "母性原型的滋养与吞噬双重面向",
        "keywords": "丰饶 | 创造 | 感官 | 母性 | 自然",
        "love_upright": "关系成熟稳定，充满滋养和亲密。可能怀孕或家庭扩展。享受感官之乐，创造温馨的家庭氛围。",
        "love_reversed": "关系窒息，过度付出导致失衡。控制欲强的母性，或过度依赖伴侣。需要个人空间和独立。",
        "career_upright": "创意项目成功，或进入管理/HR角色。女性贵人相助，适合美容、艺术、教育、农业相关行业。",
        "career_reversed": "项目停滞，职场妈妈困境（工作与家庭冲突）。寻求支持系统，避免过度承担他人工作。",
        "wealth_upright": "投资开花结果，被动收入增加（如房租、股息）。享受劳动成果，适度奖励自己。适合艺术品投资。",
        "wealth_reversed": "过度消费，奢侈品上瘾，或依赖他人财务。建立独立，避免情绪化购物。",
        "health_upright": "生育力旺盛，身体充满活力。关注营养（有机食品）、自然疗法、森林浴。注意颈部和喉咙健康。",
        "health_reversed": "生育问题，或忽视自我照顾（牺牲睡眠/饮食）。优先自己的需求，避免产后抑郁。",
        "general_upright": "创造力爆发期，项目或关系进入收获阶段。滋养自己和他人，享受感官之美。与大自然连接。",
        "general_reversed": "创造力阻塞，或过度依赖他人。与自然断裂，或物质主义。回归简单生活。"
    },
    "IV_皇帝": {
        "name": "皇帝 The Emperor",
        "arcana": "大阿卡纳",
        "image": "⚔️",
        "planet": "火星",
        "zodiac": "白羊座",
        "hebrew": "ה He",
        "element": "火",
        "upright": "阳性能量的结构，权威的正当性，秩序的建立，父性的保护，战略的智慧，制度的创造，意志的钢铁",
        "reversed": "专制的暴政，僵化的控制，父权创伤，权威的恐惧，制度的暴力，情感的压抑，权力的腐败",
        "spiritual": "神圣秩序在物质世界的显化，法则的守护者",
        "psychology": "父亲原型，超我(Superego)的建构",
        "keywords": "权威 | 结构 | 控制 | 秩序 | 父性",
        "love_upright": "关系进入承诺阶段，适合结婚、购房、见家长。成熟稳重的伴侣提供安全感。建立清晰的边界和规则。",
        "love_reversed": "权力斗争，控制欲破坏关系。缺席的父亲议题，或过度保护导致窒息。尊重伴侣的独立性。",
        "career_upright": "晋升到管理职位，或创业需要系统建设。建立标准和流程，获得权威认可。适合公务员、管理层、建筑。",
        "career_reversed": "僵化结构阻碍创新，或职场霸凌（权威欺压）。寻求改变或离开，避免对抗。",
        "wealth_upright": "稳健投资（债券、定期存款），建立财务安全网。长期规划优于短期收益，适合不动产投资。",
        "wealth_reversed": "财务控制（伴侣掌控所有钱），或因恐惧而过度保守。平衡安全与成长，学习理性投资。",
        "health_upright": "建立规律作息和锻炼习惯（如力量训练）。关注骨骼、心血管和肾上腺健康。",
        "health_reversed": "压力导致高血压、心脏病，或忽视健康规则。放松控制，避免过度劳累。",
        "general_upright": "需要建立结构和纪律。你的领导力被召唤，承担责任并制定长期计划。找到你的内在权威。",
        "general_reversed": "专制控制，或逃避责任。灵性自我，或 rigid 教条。找到个人真理。"
    },
    "V_教皇": {
        "name": "教皇 The Hierophant",
        "arcana": "大阿卡纳",
        "image": "📿",
        "planet": "木星",
        "zodiac": "金牛座",
        "hebrew": "ו Vav",
        "element": "土",
        "upright": "传统的智慧，精神的传承，仪式的力量，信仰的社群，导师的指引，集体价值的认同，神圣的婚姻",
        "reversed": "教条主义的束缚，精神的僵化，反叛的个体化，打破常规，异端的觉醒，拒绝权威，自创仪式",
        "spiritual": "传统是阶梯而非牢笼，在传承中找到个人真理",
        "psychology": "集体无意识的原型，社会化的过程",
        "keywords": "传统 | 信仰 | 指引 | 学习 | 仪式",
        "love_upright": "传统婚恋模式（相亲、门当户对），或通过共同信仰连接。可能涉及婚礼仪式。适合介绍的对象，价值观契合。",
        "love_reversed": "非传统关系（异地恋、开放式关系），或价值观冲突。也可能表示秘密恋情，或拒绝婚姻束缚。",
        "career_upright": "教育、咨询、传统行业（法律、金融）发展。寻找导师指导，获得认证或执照。适合体制内工作。",
        "career_reversed": "打破行业规则，或创新被压制。评估风险，可能需要跳出传统框架创业。",
        "wealth_upright": "通过教育和认证增加收入。稳健的传统投资（蓝筹股、债券）。家族的财务支持或继承。",
        "wealth_reversed": "非传统收入来源，或质疑财务建议。独立思考，避免盲目跟随传统理财方式。",
        "health_upright": "传统医学有效（手术、药物治疗），或需要遵循既定疗程。信任专业医生，定期体检。",
        "health_reversed": "替代疗法（中医、自然疗法），或质疑诊断。寻求第二意见，避免过度医疗。",
        "general_upright": "寻求导师或传统智慧。学习已验证的路径，尊重既定的结构和仪式。找到精神导师。",
        "general_reversed": "反叛传统，或盲目跟随权威。找到个人灵性路径，避免教条主义。"
    },
    "VI_恋人": {
        "name": "恋人 The Lovers",
        "arcana": "大阿卡纳",
        "image": "💕",
        "planet": "水星",
        "zodiac": "双子座",
        "hebrew": "ז Zayin",
        "element": "风",
        "upright": "灵魂的选择，价值观的调和，神圣的结合，二元对立的超越，爱情的炼金术，关系的镜像，亚当与夏娃的原型",
        "reversed": "错误的选择，价值观的冲突，关系的失衡，诱惑的陷阱，分离的痛苦，未承诺的恐惧，自我的分裂",
        "spiritual": "通过他者认识自我，爱是灵魂的镜子",
        "psychology": "阿尼玛/阿尼姆斯的投射与整合",
        "keywords": "爱情 | 选择 | 和谐 | 结合 | 价值观",
        "love_upright": "深刻的灵魂伴侣关系，或需要做出关系选择（二选一）。价值观的统一带来和谐，适合订婚、同居。",
        "love_reversed": "关系失衡，或选择带来的后悔（选错人）。沟通价值观差异，避免为结婚而结婚。",
        "career_upright": "合作伙伴关系，或需要选择职业道路（跳槽vs留守）。价值观优先于金钱，选择符合理想的工作。",
        "career_reversed": "合作破裂，或职业选择失误。重新评估优先级，避免高薪但违背价值观的工作。",
        "wealth_upright": "共同财务决策（合并账户、共同购房），或通过关系获益（伴侣资助创业）。价值观影响消费。",
        "wealth_reversed": "财务决策失误，或价值观冲突导致损失（如伴侣乱花钱）。明确财务边界。",
        "health_upright": "身心整合，或关系影响健康（好的伴侣带来健康习惯）。平衡个人与关系需求。",
        "health_reversed": "关系压力影响健康（如焦虑、失眠），或忽视自我需求。优先照顾自己的身体。",
        "general_upright": "重要选择时刻，价值观的校准。灵魂伴侣连接，通过关系反映自我，学习无条件的爱。",
        "general_reversed": "错误选择，或依赖而非真爱。寻找外在拯救者，或关系作为逃避。先爱自己。"
    },
    "VII_战车": {
        "name": "战车 The Chariot",
        "arcana": "大阿卡纳",
        "image": "🏆",
        "planet": "月亮",
        "zodiac": "巨蟹座",
        "hebrew": "ח Het",
        "element": "水",
        "upright": "意志的胜利，对立力量的驾驭，决心的钢铁，目标的专注，克服障碍的勇气，成功的征服，自我掌控的大师",
        "reversed": "失控的冲突，方向的迷失，侵略性的失败，内在的撕裂，意志的崩溃，未解决的矛盾，傲慢的坠落",
        "spiritual": "通过掌控对立面实现灵魂的整合",
        "psychology": "自我与阴影的对抗，意志力的考验",
        "keywords": "胜利 | 意志 | 决心 | 控制 | 克服",
        "love_upright": "主动追求，或克服关系障碍（异地、家庭反对）。决心带来突破，适合表白、复合。掌控关系节奏。",
        "love_reversed": "控制欲破坏关系，或冲动导致后悔。放慢速度，避免强迫对方，尊重伴侣的自主性。",
        "career_upright": "项目推进，竞争激烈但有利（竞标、竞选）。专注目标不被分心，适合销售、项目管理、竞技体育。",
        "career_reversed": "项目失控，或职场冲突（权力斗争）。重新评估策略，避免两败俱伤。",
        "wealth_upright": "通过决心增加收入（加班、兼职），或克服财务障碍（还清债务）。坚持策略，不轻言放弃。",
        "wealth_reversed": "冲动决策导致损失，或财务失控（赌博、投机失败）。寻求专业帮助，建立预算。",
        "health_upright": "战胜疾病，或通过意志改善健康（减肥、戒烟）。身心整合，适合高强度运动（跑步、拳击）。",
        "health_reversed": "过度消耗，或忽视身体信号（疲劳驾驶、过度训练）。平衡努力与休息，避免运动伤害。",
        "general_upright": "通过意志力和专注克服障碍。成功需要驾驭对立力量而非压抑。转化恐惧为力量。",
        "general_reversed": "失控，或侵略性失败。内在冲突外显，需要整合而非压制。避免傲慢。"
    },
    "VIII_力量": {
        "name": "力量 Strength",
        "arcana": "大阿卡纳",
        "image": "🦁",
        "planet": "太阳",
        "zodiac": "狮子座",
        "hebrew": "ט Tet",
        "element": "火",
        "upright": "内在的力量，勇气的温柔，以柔克刚的智慧，本能的驯服，耐心的美德，自信的绽放，灵魂的坚韧",
        "reversed": "软弱的屈服，暴力的失控，自信的崩塌，耐心的耗尽，恐惧的支配，压抑的爆发，力量的误用",
        "spiritual": "真正的力量来自接纳而非对抗",
        "psychology": "本我的驯服，情绪调节的能力",
        "keywords": "勇气 | 耐心 | 内在 | 柔和 | 坚韧",
        "love_upright": "关系的深度承诺，或温柔的坚持修复裂痕。耐心是关键，用理解和包容而非控制维系关系。",
        "love_reversed": "依赖或控制，恐惧失去导致的行为（查手机、限制社交）。建立自信，信任伴侣。",
        "career_upright": "通过坚持和软实力成功（客户关系、团队协作），而非强硬。长期关系建设，适合HR、客服、培训。",
        "career_reversed": "被欺负或无法主张，或侵略性沟通。 assertiveness 训练，学会温柔而坚定地表达边界。",
        "wealth_upright": "稳健增长，耐心投资（定投、复利）。避免高风险投机，财富来自持续积累而非一夜暴富。",
        "wealth_reversed": "恐惧驱动决策（恐慌性抛售），或无力管理财务。寻求支持，学习理财知识。",
        "health_upright": "通过温和疗法疗愈（瑜伽、太极、冥想）。关注情绪健康，心脏和脊柱强壮。",
        "health_reversed": "压抑情绪影响身体（如心脏病、背痛），或慢性疲劳。释放情绪，避免生闷气。",
        "general_upright": "真正的力量来自温柔的坚持。以柔克刚，用耐心而非暴力达成目标。慈悲的力量。",
        "general_reversed": "软弱或压抑的愤怒，或暴力的控制。找到力量的平衡，找回内在权威。"
    },
    "IX_隐者": {
        "name": "隐者 The Hermit",
        "arcana": "大阿卡纳",
        "image": "🏔️",
        "planet": "水星",
        "zodiac": "处女座",
        "hebrew": "י Yod",
        "element": "土",
        "upright": "孤独的智慧，内在的探索，真理的寻求，灵魂的退隐，导师的内在化，灯火的指引，沉思的力量",
        "reversed": "孤立的逃避，迷失的方向，拒绝帮助，抑郁的深渊，社交的退缩，固执的孤立，逃避责任",
        "spiritual": "在孤独中与更高自我相遇",
        "psychology": "个体化过程的退行与整合",
        "keywords": "内省 | 独处 | 真理 | 指引 | 智慧",
        "love_upright": "独处期（单身最好时光），或灵魂伴侣的寻找。先完整自己，适合独处充电，暂时离开喧嚣社交。",
        "love_reversed": "孤立导致孤独，或拒绝关系（恐婚、回避型依恋）。平衡独处与连接，避免过度封闭。",
        "career_upright": "研究、写作或独立工作有利。避免社交消耗，适合学者、分析师、自由职业。内在智慧指导决策。",
        "career_reversed": "过度孤立错失机会，或拒绝合作。适度社交，参与必要的会议和行业活动。",
        "wealth_upright": "节省和规划，而非扩张。内在价值重估（断舍离、极简主义）。研究投资策略而非跟风。",
        "wealth_reversed": "财务孤立（不寻求帮助），或拒绝专业建议。咨询理财顾问，避免闭门造车。",
        "health_upright": "需要休息和恢复，或慢性问题需要深入检查（找出根本原因）。关注肠道和神经系统。",
        "health_reversed": "忽视健康问题，或自我诊断失误。寻求专业第二意见，避免延误治疗。",
        "general_upright": "退隐以寻求内在真理。答案在静默中，而非外界噪音。导师在内在，记录洞见。",
        "general_reversed": "孤立逃避，或拒绝帮助。灵性逃避现实，或孤独成瘾。整合内外。"
    },
    "X_命运之轮": {
        "name": "命运之轮 Wheel of Fortune",
        "arcana": "大阿卡纳",
        "image": "☸️",
        "planet": "木星",
        "zodiac": "射手座",
        "hebrew": "כ Kaf",
        "element": "火",
        "upright": "命运的转折，周期的循环，机遇的降临，业力的释放，幸运的风向，进化的螺旋，宇宙的同步性",
        "reversed": "厄运的停滞，抗拒改变，循环的陷阱，错失的良机，业力的债务，外部的控制，被动的受害者",
        "spiritual": "臣服于更大的循环，在变化中找到中心",
        "psychology": "外部 locus of control，命运的归因",
        "keywords": "命运 | 转折 | 周期 | 机遇 | 业",
        "love_upright": "关系进入新阶段（同居、订婚、意外相遇）。顺应自然发展，命运的安排带来灵魂伴侣。",
        "love_reversed": "关系停滞，或错过机会（前任已move on）。检查是否抗拒改变，主动创造机会。",
        "career_upright": "机会突然出现（猎头挖角、公司变动带来升职）。保持开放，幸运来自准备加机遇。",
        "career_reversed": "机会错失，或行业下行。准备下一个周期，提升技能等待时机。",
        "wealth_upright": "意外之财（奖金、遗产、投资回报）。顺应市场趋势，但保持弹性，见好就收。",
        "wealth_reversed": "损失或延迟，或赌博失败。重建基础，避免逆势而为，等待下一个上升周期。",
        "health_upright": "健康周期变化（好转或需调整），或发现新疗法。顺应身体节奏，不要强迫。",
        "health_reversed": "慢性问题，或忽视周期信号（如季节性忧郁）。耐心恢复，接受自然的起伏。",
        "general_upright": "命运之轮转动，带来转折点。顺应变化而非抗拒，臣服于更大计划。",
        "general_reversed": "抗拒改变，或厄运感。业力的挑战，面对课题，准备下一个上升周期。"
    },
    "XI_正义": {
        "name": "正义 Justice",
        "arcana": "大阿卡纳",
        "image": "⚖️",
        "planet": "金星",
        "zodiac": "天秤座",
        "hebrew": "ל Lamed",
        "element": "风",
        "upright": "因果的法则，公正的平衡，责任的承担，诚实的面对，清晰的判断，道德的勇气，真理的剑与秤",
        "reversed": "不公的倾斜，逃避责任，谎言的编织，偏见的判断，道德的妥协，因果的延迟，自欺的迷雾",
        "spiritual": "每一个选择都在书写灵魂的 karma",
        "psychology": "道德发展的阶段，公正的判断力",
        "keywords": "公正 | 因果 | 责任 | 诚实 | 判断",
        "love_upright": "关系的清算（过去行为的结果显现），或承诺的兑现。公平和平衡是关键，适合签署婚前协议。",
        "love_reversed": "关系失衡（一方付出太多），或指责游戏。承担责任而非指责，避免计算得失。",
        "career_upright": "法律、咨询或调解有利。公正带来长期成功，适合律师、法官、HR。合同谈判公平互利。",
        "career_reversed": "职场不公（性别歧视、薪酬不公），或法律问题。寻求正义或离开，保留证据。",
        "wealth_upright": "财务公正（分账、遗产分配），或法律事务有利。诚实申报税务，长期看诚实最划算。",
        "wealth_reversed": "财务不公，或债务问题。面对现实制定还款计划，避免逃避导致信用破产。",
        "health_upright": "诊断明确，或需要面对健康真相（如体检异常）。诚实面对身体，定期检查。",
        "health_reversed": "忽视症状，或自我惩罚（内疚导致疾病）。宽恕自己，释放内疚。",
        "general_upright": "因果法则运作，你收获所播种的。每一个选择都在书写灵魂的 karma。",
        "general_reversed": "不公，或逃避责任。业力的逃避，或自我惩罚。诚实面对自己。"
    },
    "XII_倒吊人": {
        "name": "倒吊人 The Hanged Man",
        "arcana": "大阿卡纳",
        "image": "🙃",
        "planet": "海王星",
        "zodiac": "双鱼座",
        "hebrew": "מ Mem",
        "element": "水",
        "upright": "牺牲的转化，新视角的获得，耐心的等待，放手的智慧，颠倒的价值，臣服的艺术，殉道者的启示",
        "reversed": "无谓的牺牲，固执的抵抗，拖延的逃避，受害者的情结，拒绝改变，停滞的困境，被动的攻击",
        "spiritual": "通过悬挂获得灵魂的视角转换",
        "psychology": "认知重构，固着与释放的辩证",
        "keywords": "牺牲 | 等待 | 视角 | 臣服 | 转化",
        "love_upright": "为关系牺牲（暂停事业、异地迁就），或需要空间重新审视。暂停带来清晰，顺其自然。",
        "love_reversed": "牺牲不被珍惜（单方面付出），或拖延决策（不愿分手也不愿承诺）。设定界限，停止殉道。",
        "career_upright": "职业暂停（进修、育儿、旅行），或项目延迟。利用时间反思和学习，新视角带来突破。",
        "career_reversed": "无效坚持（死胡同工作），或错过机会。评估是否该行动，避免为沉没成本继续投入。",
        "wealth_upright": "财务牺牲（资助家人、投资冻结），或长期视角看暂时损失。信任宇宙的安排。",
        "wealth_reversed": "无谓损失，或拖延处理财务（如坏账）。面对现实，及时止损。",
        "health_upright": "需要休息和恢复，或尝试非常规疗法（能量疗愈、断食）。信任身体的自愈力。",
        "health_reversed": "忽视需要休息的信号（ burnout），或无效治疗。寻求第二意见，换医生或疗法。",
        "general_upright": "暂停行动，臣服于更大智慧。通过悬挂获得灵魂的视角转换，颠倒看世界。",
        "general_reversed": "无谓牺牲，或抗拒必要的暂停。 martyrdom，健康的服务边界。"
    },
    "XIII_死神": {
        "name": "死神 Death",
        "arcana": "大阿卡纳",
        "image": "💀",
        "planet": "冥王星",
        "zodiac": "天蝎座",
        "hebrew": "נ Nun",
        "element": "水",
        "upright": "必要的结束，转化的门槛，重生的前奏，过去的释放，蜕变的痛苦，新周期的分娩，凤凰的灰烬",
        "reversed": "抗拒的拖延，恐惧的改变，停滞的腐烂，未完成的告别，复活的拒绝，依赖的牢笼，重生的恐惧",
        "spiritual": "死亡是最伟大的老师，教导我们放下",
        "psychology": "分离焦虑，存在主义的死亡意识",
        "keywords": "结束 | 转化 | 新生 | 放下 | 蜕变",
        "love_upright": "关系的结束，或深刻的转化（从恋人变朋友，或相反）。放手才能新生，结束即开始。",
        "love_reversed": "无法放手，或关系的僵尸状态（形式上在一起但心已死）。勇敢结束，避免互相折磨。",
        "career_upright": "职业阶段的结束（被裁员、转行），或行业的消亡。准备转型，旧的不去新的不来。",
        "career_reversed": "停滞的职业，或恐惧改变。小死亡优于大死亡，主动求变比被动裁员好。",
        "wealth_upright": "财务模式的结束（如停止亏损的投资），或重大转变。接受损失，重建更健康的财务结构。",
        "wealth_reversed": "财务僵尸，或无法止损。接受现实，避免越陷越深。",
        "health_upright": "旧健康模式的死亡（如戒烟、改变饮食），或慢性问题的终结。新生开始，细胞更新。",
        "health_reversed": "忽视健康警告（如肿瘤早期信号），或拒绝改变生活方式。面对真相，预防优于治疗。",
        "general_upright": "必要的结束，为新开始腾出空间。转化是痛苦的，但是成长的唯一路径。",
        "general_reversed": "抗拒结束，或停滞的腐烂。恐惧自我死亡，信任转化。"
    },
    "XIV_节制": {
        "name": "节制 Temperance",
        "arcana": "大阿卡纳",
        "image": "🏺",
        "planet": "木星",
        "zodiac": "射手座",
        "hebrew": "ס Samekh",
        "element": "火",
        "upright": "炼金的艺术，对立面的融合，耐心的调和，中庸的智慧，流动的平衡，疗愈的整合，天使的守护",
        "reversed": "极端的摇摆，失衡的冲突，过度的放纵，缺乏的节制，融合的失败，急躁的强求，断裂的连接",
        "spiritual": "在二元对立中找到神圣的第三条路",
        "psychology": "自我与超我的整合，冲动控制",
        "keywords": "平衡 | 调和 | 耐心 | 中庸 | 炼金",
        "love_upright": "关系的调和（磨合期成功），或寻找平衡。避免极端，接纳对方的不完美。",
        "love_reversed": "关系极端（时而如胶似漆时而冷战），或无法妥协。寻找中间地带，避免非黑即白。",
        "career_upright": "多项目平衡，或跨领域整合（斜杠青年）。耐心带来和谐，避免过度工作。",
        "career_reversed": "过度工作，或项目失衡（都想要但都做不好）。重新优先排序，学会说不。",
        "wealth_upright": "收支平衡，或多元投资（分散风险）。避免孤注一掷，稳健复利增长。",
        "wealth_reversed": "财务极端（要么一毛不拔要么挥霍无度），或投资失衡。多元化，留足应急金。",
        "health_upright": "身心平衡，或整合疗法（中西医结合）。 moderation 是关键，适量运动饮食。",
        "health_reversed": "过度或不足（过度健身或完全不动），或忽视平衡。建立规律，避免极端饮食。",
        "general_upright": "炼金的艺术，对立面的融合。找到神圣的中道，炼金术的完成。",
        "general_reversed": "极端摇摆，或失衡。急躁的强求，需要重新找到中心。"
    },
    "XV_恶魔": {
        "name": "恶魔 The Devil",
        "arcana": "大阿卡纳",
        "image": "😈",
        "planet": "土星",
        "zodiac": "摩羯座",
        "hebrew": "ע Ayin",
        "element": "土",
        "upright": "欲望的诚实，物质的力量，阴影的拥抱，成瘾的模式，束缚的觉察，本能的解放，权力的游戏",
        "reversed": "枷锁的打破，觉醒的时刻，依赖的解脱，阴影的整合，自由的 reclaim，模式的打破，控制的释放",
        "spiritual": "通过面对恶魔，发现自我施加的锁链",
        "psychology": "阴影原型，成瘾与强迫行为",
        "keywords": "欲望 | 束缚 | 物质 | 成瘾 | 阴影",
        "love_upright": "强烈的性吸引力，或依赖的关系（共生关系）。区分爱与成瘾，觉察束缚的存在即是解脱开始。",
        "love_reversed": "解脱依赖关系（走出PUA、戒除情瘾），或打破成瘾。自由但孤独，独立但成长。",
        "career_upright": "高薪但束缚的工作（金手铐），或职场权力游戏。评估代价，觉察即自由。",
        "career_reversed": "离开束缚工作，或打破职场潜规则。代价评估，可能损失物质舒适但获得自由。",
        "wealth_upright": "物质成功，但财务束缚（房贷、债务）。检查消费模式，是需求还是欲望？",
        "wealth_reversed": "债务解脱，或财务独立。打破物质主义，简朴生活的自由。",
        "health_upright": "成瘾影响健康（烟酒、甜食），或身体作为束缚（过度整容）。整体疗愈，面对阴影。",
        "health_reversed": "克服成瘾，或拒绝面对（否认问题）。诚实面对，寻求专业戒瘾帮助。",
        "general_upright": "面对欲望和成瘾的模式。锁链是自加的，觉察是解脱的开始。",
        "general_reversed": "枷锁的打破，或否认阴影。觉醒的时刻，自由的 reclaim。"
    },
    "XVI_塔": {
        "name": "塔 The Tower",
        "arcana": "大阿卡纳",
        "image": "🌩️",
        "planet": "火星",
        "zodiac": "白羊座",
        "hebrew": "פ Pe",
        "element": "火",
        "upright": "突变的觉醒，虚假结构的崩塌，必要的破坏，闪电的启示，解放的危机，真相的强制，旧我的死亡",
        "reversed": "逃避的灾难，延迟的崩塌，内在的动荡，轻微的预警，幸存的后遗症，渐进的变化，恐惧的回避",
        "spiritual": "神圣的破坏清除阻碍灵魂成长的一切",
        "psychology": " ego 的崩溃，防御机制的瓦解",
        "keywords": "突变 | 觉醒 | 破坏 | 真相 | 解放",
        "love_upright": "关系的突变（突然分手、发现出轨），或真相的揭露。建立在谎言上的崩塌，虽然痛苦但必要。",
        "love_reversed": "关系中的紧张（濒临破裂但还撑着），或避免面对真相。勇敢沟通，主动改变比被动崩塌好。",
        "career_upright": "突然的失业，或公司变动（裁员、并购）。旧结构的必要死亡，为新机会腾出空间。",
        "career_reversed": "避免必要的改变，或内在的危机（倦怠、抑郁）。主动变革，避免被裁员。",
        "wealth_upright": "突然的损失（投资崩盘、被骗），或意外的支出。重建更真实的基础，学习风险管控。",
        "wealth_reversed": "避免财务现实（如不看账单），或缓慢的崩溃。面对现实，预防优于治疗。",
        "health_upright": "急性危机（心脏病发作、意外），或诊断的震惊。但也带来真正的疗愈，改变生活方式。",
        "health_reversed": "忽视警告信号（如高血压不控制），或慢性危机。预防优于治疗，主动体检。",
        "general_upright": "突然的变化，虚假结构的崩塌。虽然痛苦，但这是必要的觉醒，神圣的破坏。",
        "general_reversed": "逃避必要的改变，或内在的动荡。灵性的傲慢，避免自我死亡。"
    },
    "XVII_星星": {
        "name": "星星 The Star",
        "arcana": "大阿卡纳",
        "image": "⭐",
        "planet": "天王星",
        "zodiac": "水瓶座",
        "hebrew": "צ Tsade",
        "element": "风",
        "upright": "希望的灯塔，灵感的源泉，宁静的疗愈，精神的指引，未来的愿景，信心的重建，宇宙的祝福",
        "reversed": "绝望的阴影，信心的丧失，灵感的枯竭，空虚的孤独，拒绝的希望，未来的恐惧， disconnect",
        "spiritual": "在黑暗之后，星辰指引灵魂的方向",
        "psychology": "希望作为生存机制，未来的导向",
        "keywords": "希望 | 灵感 | 宁静 | 疗愈 | 愿景",
        "love_upright": "疗愈后的新关系，或关系的深化（经历危机后更亲密）。希望和信任恢复，相信爱情。",
        "love_reversed": "失去希望，或理想化伴侣（把对方当拯救者）。现实检查，先成为自己的星星。",
        "career_upright": "灵感项目，或梦想职业（终于做到喜欢的工作）。跟随愿景而非金钱，宇宙支持你。",
        "career_reversed": "梦想破灭，或缺乏灵感（职业倦怠）。重新连接初心，寻找工作的意义。",
        "wealth_upright": "希望恢复，或意外帮助（贵人相助、奖金）。感恩和分享，慈善捐赠带来丰盛。",
        "wealth_reversed": "绝望，或财务理想化（如相信彩票）。务实计划，建立可行的财务目标。",
        "health_upright": "疗愈的希望，或新疗法有效（奇迹康复）。积极心态加速恢复，相信身体的智慧。",
        "health_reversed": "失去希望影响疗愈，或拒绝治疗（放弃治疗）。寻求支持，加入病友互助团体。",
        "general_upright": "黑暗后的希望，灵魂的疗愈。信任宇宙的善意，愿景正在显化。",
        "general_reversed": "绝望，或失去信心。与源头断开，需要 grounded 行动。"
    },
    "XVIII_月亮": {
        "name": "月亮 The Moon",
        "arcana": "大阿卡纳",
        "image": "🌕",
        "planet": "月亮",
        "zodiac": "双鱼座",
        "hebrew": "ק Qof",
        "element": "水",
        "upright": "潜意识的深海，幻象的面纱，恐惧的投射，直觉的增强，梦境的讯息，未知的探索，阴影的旅程",
        "reversed": "恐惧的消散，真相的浮现，迷雾的散去，幻觉的清醒，直觉的阻塞，拒绝的阴影，逃避的真相",
        "spiritual": "穿越恐惧的迷雾，找到内在的光",
        "psychology": "投射机制，恐惧与焦虑的源头",
        "keywords": "幻象 | 恐惧 | 直觉 | 潜意识 | 阴影",
        "love_upright": "潜意识的关系模式（重复父母的关系），或秘密（隐瞒过去）。直觉告诉你真相，面对恐惧。",
        "love_reversed": "秘密暴露，或恐惧释放（如出柜、坦白）。清晰带来自由，但也可能关系结束。",
        "career_upright": "隐藏的职场动态（办公室政治），或创意项目（艺术、电影）。信任直觉，提防小人。",
        "career_reversed": "真相大白（发现被骗），或直觉错误（误判形势）。理性评估， grounded 验证。",
        "wealth_upright": "隐藏的财务因素（隐形支出），或直觉的投资（预感）。研究但信任感觉，注意诈骗。",
        "wealth_reversed": "财务清晰，或骗局暴露。面对现实，及时处理债务。",
        "health_upright": "潜意识影响健康（心因性疾病），或梦境的讯息（预知梦）。整体健康观，关注心理健康。",
        "health_reversed": "诊断明确，或恐惧释放（疑病症消除）。积极治疗，不要自己吓自己。",
        "general_upright": "潜意识的浮现，穿越恐惧的迷雾。灵性觉醒的混乱期，记录梦境。",
        "general_reversed": "恐惧消散，或更深的欺骗。穿越迷雾， grounded 验证。"
    },
    "XIX_太阳": {
        "name": "太阳 The Sun",
        "arcana": "大阿卡纳",
        "image": "☀️",
        "planet": "太阳",
        "zodiac": "狮子座",
        "hebrew": "ר Resh",
        "element": "火",
        "upright": "成功的荣耀，喜悦的绽放，活力的充盈，真理的照耀，纯真的回归，意识的觉醒，生命的庆典",
        "reversed": "暂时的阴霾，成功的延迟，过度乐观，幼稚的拒绝，活力的低落，自我的遮蔽，快乐的表面",
        "spiritual": "灵魂达到意识的顶峰，与源头的连接",
        "psychology": "自我实现，积极心理学的巅峰",
        "keywords": "成功 | 喜悦 | 活力 | 真理 | 纯真",
        "love_upright": "关系的黄金期（蜜月期），或遇到真爱（灵魂认出彼此）。快乐和真实，做最真实的自己。",
        "love_reversed": "表面的快乐（粉饰太平），或自我的冲突（谁说了算）。真实沟通，不要假装幸福。",
        "career_upright": "职业成功（达到行业顶尖），或项目的完成。认可和奖励，享受成就。",
        "career_reversed": "延迟的成功，或骄傲导致问题（得罪人）。谦卑，持续努力，不要炫耀。",
        "wealth_upright": "财务成功（目标达成），或投资的回报。享受成果，适度消费奖励自己。",
        "wealth_reversed": "延迟的回报，或过度消费（赚多花多）。规划未来，储蓄以备不时之需。",
        "health_upright": "健康的巅峰，或疾病的痊愈。活力和生命力，适合户外活动、晒太阳。",
        "health_reversed": "暂时的低落，或忽视小问题（如轻微症状）。预防性护理，不要过度自信。",
        "general_upright": "成功的巅峰，喜悦的绽放。真实的自我照耀，与源头的直接连接。",
        "general_reversed": "暂时的阴霾，或过度乐观。灵性自我，需要深度连接。"
    },
    "XX_审判": {
        "name": "审判 Judgement",
        "arcana": "大阿卡纳",
        "image": "📯",
        "planet": "冥王星",
        "zodiac": "天蝎座/双鱼座",
        "hebrew": "ש Shin",
        "element": "火/水",
        "upright": "重生的召唤，过去的清算，觉醒的号角，宽恕的恩典，新生活的开始，灵魂的评估，业力的完成",
        "reversed": "拒绝的召唤，逃避的评估，自责的深渊，错失的良机，停滞的过去，未完成的告别，重生的恐惧",
        "spiritual": "听从灵魂的召唤，回应更高的目的",
        "psychology": "自我评估，人生意义的重构",
        "keywords": "重生 | 觉醒 | 评价 | 清算 | 宽恕",
        "love_upright": "关系的重生（破镜重圆），或旧情复燃（二次吸引）。宽恕和新的开始，放下过去的不快。",
        "love_reversed": "无法宽恕，或拒绝新开始（沉溺于过去）。放下过去，才能拥抱未来。",
        "career_upright": "职业的重生（转业成功），或召唤新方向（找到天职）。跟随内心的呼唤，响应更高的目的。",
        "career_reversed": "拒绝改变，或职业停滞（舒适圈）。评估是否该响应召唤，避免后悔。",
        "wealth_upright": "财务的重生（债务还清），或遗产。清算过去，开始新章，学习财务知识。",
        "wealth_reversed": "财务停滞，或拒绝面对（逃避债务）。清算债务，面对现实。",
        "health_upright": "健康的重生（重病康复），或生活方式的改变（养生）。响应身体的呼唤，倾听信号。",
        "health_reversed": "忽视健康呼唤（如身体警告），或拒绝改变（明知故犯）。面对真相，改变习惯。",
        "general_upright": "重生的召唤，回应灵魂的呼唤。宽恕和新的开始，新生活的开始。",
        "general_reversed": "拒绝召唤，或自我评判。宽恕自己，才能重生。"
    },
    "XXI_世界": {
        "name": "世界 The World",
        "arcana": "大阿卡纳",
        "image": "🌍",
        "planet": "土星",
        "zodiac": "摩羯座/金牛座/狮子座/天蝎座",
        "hebrew": "ת Tav",
        "element": "土",
        "upright": "完成的圆满，成就的庆典，整合的完满，周期的闭合，宇宙的同频，旅行的完成，灵魂的回家",
        "reversed": "未完成的悬置，延迟的闭合，缺乏的 closure，停滞的循环，未整合的部分，回家的阻碍，最后的考验",
        "spiritual": "一个伟大周期的完成，准备新的螺旋",
        "psychology": "自我实现的高峰，荣格的个体化完成",
        "keywords": "完成 | 圆满 | 成就 | 整合 | 闭合",
        "love_upright": "关系的圆满（修成正果），或单身的完整（享受独处）。自我完整带来关系，而非关系带来完整。",
        "love_reversed": "关系的不完整（长期暧昧不结婚），或依赖（害怕单身）。先完整自己，再进入关系。",
        "career_upright": "职业的巅峰（行业专家），或项目的完美完成。认可和成就，享受成功的果实。",
        "career_reversed": "项目延迟，或完美主义（永不满足）。完成优于完美，及时交付。",
        "wealth_upright": "财务的圆满（财务自由），或目标的达成。享受和分享，慈善捐赠。",
        "wealth_reversed": "目标未达成，或财务不完整（总有缺口）。重新评估目标，知足常乐。",
        "health_upright": "健康的圆满（身心整合），或疗愈的完成。整体健康，准备下一个挑战。",
        "health_reversed": "慢性问题，或忽视整体健康（头痛医头）。综合疗法，身心整合。",
        "general_upright": "伟大的完成，周期的闭合。整合所有经验，准备新的螺旋。",
        "general_reversed": "未完成，或逃避闭合。面对最后的课题，完成才能开始。"
    }
}

# 牌阵系统
SPREADS = {
    "单张神谕": {
        "positions": ["灵魂讯息"],
        "description": "抽取一张牌，获取当下最需要的宇宙指引",
        "cards": 1
    },
    "时间之轮": {
        "positions": ["根源·过去", "显化·现在", "趋势·未来"],
        "description": "探索时间线上的能量流动，理解因果链条",
        "cards": 3
    },
    "灵魂三角": {
        "positions": ["意识·已知", "潜意识·隐藏", "超意识·指引"],
        "description": "映射心灵的三个层面，整合分裂的自我",
        "cards": 3
    },
    "关系之镜": {
        "positions": ["你的能量", "对方的能量", "关系的本质", "发展的建议"],
        "description": "洞察人际关系的动态，找到和谐的钥匙",
        "cards": 4
    },
    "十字roads": {
        "positions": ["核心课题", " crossing 挑战", "根源基础", "近期过去", "可能未来", "自我态度", "环境影响", "希望恐惧", "最终结果"],
        "description": "凯尔特十字阵，最完整的生命全景扫描",
        "cards": 10
    }
}

# 问题类型映射
QUESTION_TYPES = {
    "综合": "general",
    "感情": "love", 
    "事业": "career",
    "财富": "wealth",
    "健康": "health"
}

# 自定义CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Noto+Serif+SC:wght@400;700&display=swap');

.main {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    color: #e0e0e0;
    font-family: 'Noto Serif SC', serif;
}

.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
}

.title-text {
    font-family: 'Cinzel', serif;
    text-align: center;
    background: linear-gradient(45deg, #ffd700, #ffed4e, #ffd700);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 3em;
    text-shadow: 0 0 30px rgba(255, 215, 0, 0.3);
}

.subtitle {
    text-align: center;
    color: #b8b8d1;
    font-style: italic;
    margin-bottom: 2em;
}

.card-container {
    background: linear-gradient(145deg, #1a1a2e 0%, #16213e 100%);
    border: 1px solid rgba(255, 215, 0, 0.2);
    border-radius: 15px;
    padding: 20px;
    margin: 10px 0;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    transition: all 0.3s ease;
}

.card-container:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(255, 215, 0, 0.1);
    border-color: rgba(255, 215, 0, 0.4);
}

.card-header {
    display: flex;
    align-items: center;
    margin-bottom: 15px;
    border-bottom: 1px solid rgba(255, 215, 0, 0.2);
    padding-bottom: 10px;
}

.card-icon {
    font-size: 2.5em;
    margin-right: 15px;
    filter: drop-shadow(0 0 10px rgba(255, 215, 0, 0.5));
}

.card-title {
    font-family: 'Cinzel', serif;
    font-size: 1.4em;
    color: #ffd700;
    margin: 0;
}

.card-position {
    color: #b8b8d1;
    font-size: 0.9em;
    font-style: italic;
}

.card-meta {
    display: flex;
    gap: 15px;
    margin: 10px 0;
    font-size: 0.85em;
    color: #a0a0c0;
}

.meta-tag {
    background: rgba(255, 215, 0, 0.1);
    padding: 3px 10px;
    border-radius: 12px;
    border: 1px solid rgba(255, 215, 0, 0.2);
}

.meaning-box {
    background: rgba(0, 0, 0, 0.2);
    border-left: 3px solid #ffd700;
    padding: 15px;
    margin: 10px 0;
    border-radius: 0 8px 8px 0;
}

.upright { border-left-color: #90EE90; }
.reversed { border-left-color: #ff6b6b; }

.deep-meaning {
    background: rgba(138, 43, 226, 0.1);
    border: 1px solid rgba(138, 43, 226, 0.3);
    padding: 12px;
    margin: 10px 0;
    border-radius: 8px;
    font-size: 0.95em;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.5), transparent);
    margin: 30px 0;
}

.ritual-box {
    background: linear-gradient(145deg, #2d1b4e 0%, #1a1a2e 100%);
    border: 1px solid rgba(138, 43, 226, 0.3);
    border-radius: 12px;
    padding: 20px;
    margin: 20px 0;
}

input[type="text"] {
    background: rgba(0, 0, 0, 0.3) !important;
    color: #e0e0e0 !important;
    border: 1px solid rgba(255, 215, 0, 0.3) !important;
    border-radius: 8px !important;
}

.stButton>button {
    background: linear-gradient(45deg, #ffd700, #ffed4e) !important;
    color: #1a1a2e !important;
    font-weight: bold !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 15px 30px !important;
    font-size: 1.1em !important;
    box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3) !important;
    transition: all 0.3s !important;
}

.stButton>button:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 6px 25px rgba(255, 215, 0, 0.5) !important;
}

.sidebar .block-container {
    background: rgba(15, 12, 41, 0.8) !important;
}
</style>
""", unsafe_allow_html=True)

# 侧边栏
with st.sidebar:
    st.markdown("### 🌙 阿卡西档案")
    st.markdown("---")
    
    # 今日能量
    today = datetime.now()
    moon_phase = ["🌑 新月", "🌒 峨眉月", "🌓 上弦月", "🌔 盈凸月", 
                  "🌕 满月", "🌖 亏凸月", "🌗 下弦月", "🌘 残月"][(today.day % 8)]
    
    st.markdown(f"**今日**：{today.strftime('%Y年%m月%d日')}")
    st.markdown(f"**月相**：{moon_phase}")
    st.markdown(f"**星期**：{['周一','周二','周三','周四','周五','周六','周日'][today.weekday()]}")
    
    st.markdown("---")
    st.markdown("### 📚 塔罗知识")
    with st.expander("大阿卡纳"):
        st.markdown("""
        **0-10**：灵魂的外在旅程（意识发展）  
        **11-21**：灵魂的内在旅程（潜意识整合）
        
        愚人(0) → 世界(21)：完整的个体化过程
        """)
    
    with st.expander("四元素"):
        st.markdown("""
        🔥 **火**（权杖）：意志、行动、创造、激情  
        💧 **水**（圣杯）：情感、直觉、关系、潜意识  
        🌬️ **风**（宝剑）：思想、沟通、冲突、清晰  
        🌍 **土**（星币）：物质、身体、资源、稳定
        """)
    
    with st.expander("行星对应"):
        st.markdown("""
        愚人-天王星 | 魔术师-水星 | 女祭司-月亮  
        皇后-金星 | 皇帝-火星 | 教皇-木星  
        恋人-水星 | 战车-月亮 | 力量-太阳  
        隐者-水星 | 命运之轮-木星 | 正义-金星  
        倒吊人-海王星 | 死神-冥王星 | 节制-木星  
        恶魔-土星 | 塔-火星 | 星星-天王星  
        月亮-月亮 | 太阳-太阳 | 审判-冥王星  
        世界-土星
        """)

# 主页面
st.markdown('<p class="title-text">🔮 阿卡西塔罗秘典</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">"As above, so below. As within, so without."</p>', unsafe_allow_html=True)

# 占卜区域
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="ritual-box">', unsafe_allow_html=True)
    
    question = st.text_input(
        "✨ 在星光照耀下，默念你的问题", 
        placeholder="例如：我当前灵魂成长的课题是什么？这段关系的深层意义？事业转型的时机？",
        key="question"
    )
    
    # 问题类型选择
    question_type = st.selectbox(
        "🎯 选择问题类型（获取精准解读）",
        list(QUESTION_TYPES.keys()),
        index=0
    )
    
    spread_choice = st.selectbox(
        "🎴 选择神圣牌阵",
        list(SPREADS.keys()),
        format_func=lambda x: f"{x} - {SPREADS[x]['description'][:20]}..."
    )
    
    # 额外选项
    col_a, col_b = st.columns(2)
    with col_a:
        allow_reversed = st.checkbox("允许逆位", value=True, 
                                    help="逆位牌显示能量阻塞或需要内化的课题")
    with col_b:
        show_advanced = st.checkbox("深度解读", value=False,
                                   help="显示心理分析、灵性指引等深层含义")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 抽牌按钮
    if st.button("🌟 开启阿卡西记录", key="draw"):
        if not question:
            question = "灵魂当下的最高指引"
        
        # 仪式动画
        with st.spinner("正在连接阿卡西场域..."):
            time.sleep(1.5)
        
        # 记录信息
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        
        ritual_info = f"""
        <div style="text-align: center; color: #b8b8d1; margin-bottom: 20px;">
            <p>🕯️ 占卜时刻：{datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p>🙏 求问者意念：「{question}」</p>
            <p>🔮 启用牌阵：{spread_choice}（{SPREADS[spread_choice]['cards']}张牌）| 问题类型：{question_type}</p>
        </div>
        """
        st.markdown(ritual_info, unsafe_allow_html=True)
        
        # 抽牌逻辑
        spread = SPREADS[spread_choice]
        selected_cards = random.sample(list(TAROT_DECK.items()), spread['cards'])
        
        # 显示牌阵
        cols = st.columns(min(spread['cards'], 5))
        
        for idx, ((col, (card_key, card)), position) in enumerate(zip(
            zip(cols * ((spread['cards'] // len(cols)) + 1), selected_cards),
            spread['positions']
        )):
            if idx >= spread['cards']:
                break
            
            is_reversed = allow_reversed and random.random() < 0.3
            position_type = "逆位" if is_reversed else "正位"
            
            # 根据问题类型选择解读
            q_type = QUESTION_TYPES[question_type]
            if is_reversed:
                specific_meaning = card.get(f"{q_type}_reversed", card['reversed'])
            else:
                specific_meaning = card.get(f"{q_type}_upright", card['upright'])
            
            css_class = "reversed" if is_reversed else "upright"
            
            with col:
                st.markdown(f"""
                    <div class="card-container">
                        <div class="card-header">
                            <span class="card-icon">{card['image']}</span>
                            <div>
                                <p class="card-title">{card['name']}</p>
                                <p class="card-position">{position} · {position_type}</p>
                            </div>
                        </div>
                        <div class="card-meta">
                            <span class="meta-tag">🪐 {card['planet']}</span>
                            <span class="meta-tag">♈ {card['zodiac'][:6]}</span>
                            <span class="meta-tag">{card['element']}</span>
                        </div>
                        <div class="meaning-box {css_class}">
                            <strong>{'🌙 阴影面' if is_reversed else '☀️ 光明面'}</strong><br>
                            {specific_meaning}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        # 详细解读（展开）
        if show_advanced:
            st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
            st.markdown("### 📖 深度解析")
            
            for idx, ((card_key, card), position) in enumerate(zip(selected_cards, spread['positions'])):
                with st.expander(f"{card['image']} {card['name']} - {position}"):
                    q_type = QUESTION_TYPES[question_type]
                    # 显示该问题类型的深度解读
                    if is_reversed:
                        deep_upright = card.get(f"{q_type}_reversed", card['reversed'])
                    else:
                        deep_upright = card.get(f"{q_type}_upright", card['upright'])
                    
                    st.markdown(f"""
                        <div class="deep-meaning">
                            <strong>🎯 针对「{question_type}」的指引</strong><br>
                            {deep_upright}
                        </div>
                        <div class="deep-meaning">
                            <strong>🔮 灵性指引</strong><br>
                            {card['spiritual']}
                        </div>
                        <div class="deep-meaning">
                            <strong>🧠 心理分析</strong><br>
                            {card['psychology']}
                        </div>
                        <div class="deep-meaning">
                            <strong>✨ 核心关键词</strong><br>
                            {card['keywords']}
                        </div>
                        <div style="font-size: 0.85em; color: #888; margin-top: 10px;">
                            希伯来字母：{card['hebrew']} | 秘传路径：{card['arcana']}
                        </div>
                    """, unsafe_allow_html=True)
        
        # 综合神谕
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown("### 🕯️ 阿卡西神谕")
        
        # 获取最后一张牌的解读
        last_card = selected_cards[-1][1]
        q_type = QUESTION_TYPES[question_type]
        
        # 生成综合解读
        upright_count = sum(1 for _ in range(spread['cards']) if not (allow_reversed and random.random() < 0.3))
        energy_balance = "光明充盈" if upright_count > spread['cards']/2 else "阴影转化" if upright_count < spread['cards']/2 else "阴阳平衡"
        
        elements = [card['element'] for _, card in selected_cards]
        dominant_element = max(set(elements), key=elements.count)
        
        # 元素指引
        element_guide = {
            "火": "🔥 意志与行动：采取主动、展现领导力",
            "水": "💧 情感与直觉：倾听感受、允许情绪流动",
            "风": "🌬️ 思想与沟通：清晰表达、学习新知",
            "土": "🌍 物质与稳定：扎根现实、建立基础"
        }
        
        # 显示综合神谕
        last_card_name = last_card['name'].split()[0] if ' ' in last_card['name'] else last_card['name']
        
        oracle_text = f"""
        <div class="ritual-box" style="text-align: center;">
            <p style="font-size: 1.1em; color: #ffd700; margin-bottom: 15px;">
                ✨ 能量评估：{energy_balance} | 主导元素：{dominant_element}（{element_guide[dominant_element]}）✨
            </p>
            <p style="line-height: 1.8; font-style: italic;">
                亲爱的求问者，牌阵显示你正处于<strong>{last_card_name}</strong>的能量周期。
                关于你询问的「<strong>{question_type}</strong>」课题，宇宙给你的指引是：<br><br>
                {last_card.get(f'{q_type}_upright' if not is_reversed else f'{q_type}_reversed', last_card['upright' if not is_reversed else 'reversed'])}<br><br>
                记住：塔罗不是命运的判决，而是<strong style="color:#ffd700;">灵魂镜子的映照</strong>。
                你有自由意志去接纳、转化或超越这个能量模式。愿星辰指引你的道路。🌟
            </p>
        </div>
        """
        st.markdown(oracle_text, unsafe_allow_html=True)
        
        # 行动建议
        with st.expander("📋 具体行动建议"):
            first_card = selected_cards[0][1]
            st.write(f"""
            **即时行动（今天）：**
            - 冥想或记录关于「{question[:10]}...」的感受
            - 观察今天遇到的{dominant_element}元素相关事件（{"火：主动行动/热情的人" if dominant_element=='火' else "水：情绪流动/梦境" if dominant_element=='水' else "风：沟通/新信息" if dominant_element=='风' else "土：身体感受/物质细节"}）
            
            **本周重点：**
            - 整合{last_card_name}的课题，发展{last_card['keywords'].split('|')[0].strip()}的品质
            - 避免{last_card['keywords'].split('|')[1].strip() if len(last_card['keywords'].split('|'))>1 else '极端'}的极端表达
            
            **本月成长：**
            - 通过{last_card['spiritual'][:20]}...实现内在转化
            """)

# 页脚
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.caption("仅供娱乐参考 | 相信直觉，创造自己的命运")