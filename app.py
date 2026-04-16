import streamlit as st
import random
from datetime import datetime

st.set_page_config(page_title="阿卡西塔罗秘典", page_icon="🔮", layout="wide")

# 完整22张大阿卡纳深度解读
TAROT_CARDS = {
    "愚人": {
        "icon": "🃏",
        "number": "0",
        "hebrew": "Aleph",
        "planet": "天王星",
        "element": "风",
        "keywords": "开始 | 自由 | 冒险 | 纯真",
        "upright": {
            "general": "你正站在全新周期的起点，宇宙邀请你带着信任和好奇跃入未知。这不是鲁莽，而是灵魂对成长的渴望。",
            "love": "一段充满可能性的新关系，或现有关系进入新阶段。保持开放和真实，不要过度计划。",
            "career": "新机会出现，可能是跨界或创业。信任直觉，即使看起来冒险。",
            "wealth": "意外之财或新的收入来源，但避免投机。关注长期潜力而非短期利益。",
            "health": "身体渴望新的运动方式或疗愈尝试。倾听身体的信号，尝试整体疗法。",
            "spiritual": "灵魂的觉醒时刻，旧的自我正在脱落。保持初学者的开放心态。"
        },
        "reversed": {
            "general": "你可能在逃避责任，用'自由'作为恐惧的借口。或是盲目冲动，缺乏对后果的觉察。",
            "love": "承诺恐惧，或陷入不稳定的关系。区分冒险与鲁莽。",
            "career": "缺乏准备就行动，或频繁跳槽无积累。需要脚踏实地。",
            "wealth": "冲动消费或高风险投资。建立财务规划。",
            "health": "忽视身体信号，过度消耗。建立规律作息。",
            "spiritual": "逃避内在功课，用忙碌麻痹自己。面对阴影才能成长。"
        }
    },
    "魔术师": {
        "icon": "🎩",
        "number": "I",
        "hebrew": "Bet",
        "planet": "水星",
        "element": "风",
        "keywords": "创造 | 显化 | 意志 | 专注",
        "upright": {
            "general": "你拥有实现目标的所有资源，关键是专注意志。想法正在快速显化为现实，保持清晰意图。",
            "love": "主动创造你想要的关系。沟通顺畅，魅力高涨。适合表白或求婚。",
            "career": "项目启动的最佳时机。你的技能被认可，可能有晋升或新机会。",
            "wealth": "通过技能变现，或发现新的收入渠道。主动争取而非等待。",
            "health": "身心连接强大，通过正念加速疗愈。尝试自我疗愈技术。",
            "spiritual": "意识到自己是现实的共同创造者。魔法发生在专注的意图中。"
        },
        "reversed": {
            "general": "能力未发挥，或陷入自我怀疑。也可能是操纵他人，缺乏诚信。",
            "love": "沟通问题，或隐藏真实意图。关系中的权力游戏。",
            "career": "技能不被认可，或项目受阻。检查是否目标分散。",
            "wealth": "错失机会，或被虚假承诺欺骗。谨慎签约。",
            "health": "身心失调，焦虑影响身体。需要 grounding 练习。",
            "spiritual": "感到无力，或滥用灵性能力。回归服务初心。"
        }
    },
    "女祭司": {
        "icon": "🌙",
        "number": "II",
        "hebrew": "Gimel",
        "planet": "月亮",
        "element": "水",
        "keywords": "直觉 | 神秘 | 潜意识 | 智慧",
        "upright": {
            "general": "答案在你之内，而非外界。梦境、直觉和同步性正在给你讯息。保持静默和观察。",
            "love": "灵魂层面的连接，超越言语的默契。也可能表示秘密恋情或需要空间。",
            "career": "研究、分析或幕后工作有利。信任直觉的决策。",
            "wealth": "隐藏的资源或未被注意的机会。检查被遗忘的投资。",
            "health": "女性周期、荷尔蒙或情绪健康需要关注。倾听身体的智慧。",
            "spiritual": "灵性能力开启，梦境变得生动。记录梦境，学习神秘学。"
        },
        "reversed": {
            "general": "忽视直觉，过度依赖逻辑。或陷入秘密和隐瞒。",
            "love": "沟通障碍，或隐藏真实感受。也可能表示情感疏离。",
            "career": "信息不足就决策，或忽视警告信号。需要更多研究。",
            "wealth": "财务秘密暴露，或被隐藏费用困扰。彻底审查账目。",
            "health": "忽视身体信号，或荷尔蒙失调。寻求专业检查。",
            "spiritual": "灵性逃避，或直觉混乱。建立 grounding 练习。"
        }
    },
    "皇后": {
        "icon": "👑",
        "number": "III",
        "hebrew": "Dalet",
        "planet": "金星",
        "element": "土",
        "keywords": "丰饶 | 创造 | 感官 | 母性",
        "upright": {
            "general": "创造力爆发期，项目或关系进入收获阶段。滋养自己和他人，享受感官之美。",
            "love": "关系成熟稳定，充满滋养。可能怀孕或家庭扩展。享受亲密。",
            "career": "创意项目成功，或进入管理角色。女性贵人相助。",
            "wealth": "投资开花结果，被动收入增加。享受劳动成果。",
            "health": "生育力旺盛，身体充满活力。关注营养和自然疗法。",
            "spiritual": "通过自然和感官连接神圣。大地母亲是导师。"
        },
        "reversed": {
            "general": "创造力阻塞，或过度依赖他人。也可能是控制欲强的母性。",
            "love": "关系窒息，或过度付出导致失衡。需要个人空间。",
            "career": "项目停滞，或职场妈妈困境。寻求支持系统。",
            "wealth": "过度消费，或依赖他人财务。建立独立。",
            "health": "生育问题，或忽视自我照顾。优先自己的需求。",
            "spiritual": "与自然断裂，或物质主义。回归简单生活。"
        }
    },
    "皇帝": {
        "icon": "⚔️",
        "number": "IV",
        "hebrew": "He",
        "planet": "火星",
        "element": "火",
        "keywords": "权威 | 结构 | 控制 | 秩序",
        "upright": {
            "general": "需要建立结构和纪律。你的领导力被召唤，承担责任并制定长期计划。",
            "love": "关系需要承诺和边界。成熟稳重的伴侣，或进入婚姻阶段。",
            "career": "晋升到管理职位，或创业需要系统建设。建立标准和流程。",
            "wealth": "稳健投资，建立财务安全网。长期规划优于短期收益。",
            "health": "建立规律作息和锻炼习惯。关注骨骼和心血管健康。",
            "spiritual": "通过纪律和结构实现灵性成长。找到你的内在权威。"
        },
        "reversed": {
            "general": "专制控制，或逃避责任。也可能是权威议题，反抗或服从过度。",
            "love": "权力斗争，或控制欲破坏关系。也可能表示缺席的父亲议题。",
            "career": "僵化结构阻碍创新，或职场霸凌。寻求改变或离开。",
            "wealth": "财务控制，或因恐惧而过度保守。平衡安全与成长。",
            "health": "压力导致的问题，或忽视健康规则。放松控制。",
            "spiritual": "灵性自我，或 rigid 教条。找到个人真理。"
        }
    },
    "教皇": {
        "icon": "📿",
        "number": "V",
        "hebrew": "Vav",
        "planet": "木星",
        "element": "土",
        "keywords": "传统 | 信仰 | 指引 | 学习",
        "upright": {
            "general": "寻求导师或传统智慧。学习已验证的路径，尊重既定的结构和仪式。",
            "love": "传统关系模式，或通过共同信仰连接。可能涉及婚姻仪式。",
            "career": "教育、咨询或传统行业发展。寻找导师指导。",
            "wealth": "通过教育和认证增加收入。稳健的传统投资。",
            "health": "传统医学有效，或需要遵循既定疗程。信任专业。",
            "spiritual": "加入灵性团体，或回归传统修行。找到精神导师。"
        },
        "reversed": {
            "general": "反叛传统，或盲目跟随权威。找到自己的道路，但尊重经验。",
            "love": "非传统关系，或价值观冲突。也可能表示秘密恋情。",
            "career": "打破行业规则，或创新被压制。评估风险。",
            "wealth": "非传统收入来源，或质疑财务建议。独立思考。",
            "health": "替代疗法，或质疑诊断。寻求第二意见。",
            "spiritual": "个人灵性路径，或离开团体。避免教条主义。"
        }
    },
    "恋人": {
        "icon": "💕",
        "number": "VI",
        "hebrew": "Zayin",
        "planet": "水星",
        "element": "风",
        "keywords": "爱情 | 选择 | 和谐 | 结合",
        "upright": {
            "general": "重要选择时刻，价值观的校准。灵魂伴侣连接，或关系的深化。",
            "love": "深刻的灵魂伴侣关系，或需要做出关系选择。价值观的统一。",
            "career": "合作伙伴关系，或需要选择职业道路。价值观优先于金钱。",
            "wealth": "共同财务决策，或通过关系获益。价值观影响消费。",
            "health": "身心整合，或关系影响健康。平衡个人与关系需求。",
            "spiritual": "神圣婚姻，内在阴阳整合。通过关系反映自我。"
        },
        "reversed": {
            "general": "错误选择，或价值观冲突。也可能表示依赖而非真爱。",
            "love": "关系失衡，或选择带来的后悔。沟通价值观差异。",
            "career": "合作破裂，或职业选择失误。重新评估优先级。",
            "wealth": "财务决策失误，或价值观冲突导致损失。",
            "health": "关系压力影响健康，或忽视自我需求。",
            "spiritual": "寻找外在拯救者，或关系作为逃避。先爱自己。"
        }
    },
    "战车": {
        "icon": "🏆",
        "number": "VII",
        "hebrew": "Het",
        "planet": "月亮",
        "element": "水",
        "keywords": "胜利 | 意志 | 决心 | 控制",
        "upright": {
            "general": "通过意志力和专注克服障碍。成功需要驾驭对立力量而非压抑。",
            "love": "主动追求，或克服关系障碍。决心带来突破。",
            "career": "项目推进，竞争激烈但有利。专注目标不被分心。",
            "wealth": "通过决心增加收入，或克服财务障碍。坚持策略。",
            "health": "战胜疾病，或通过意志改善健康。身心整合。",
            "spiritual": "灵性战士阶段，克服内在恶魔。转化恐惧为力量。"
        },
        "reversed": {
            "general": "失控，或侵略性失败。内在冲突外显，需要整合而非压制。",
            "love": "控制欲破坏关系，或冲动导致后悔。放慢速度。",
            "career": "项目失控，或职场冲突。重新评估策略。",
            "wealth": "冲动决策导致损失，或财务失控。寻求专业帮助。",
            "health": "过度消耗，或忽视身体信号。平衡努力与休息。",
            "spiritual": "灵性自我，或逃避内在冲突。面对阴影。"
        }
    },
    "力量": {
        "icon": "🦁",
        "number": "VIII",
        "hebrew": "Tet",
        "planet": "太阳",
        "element": "火",
        "keywords": "勇气 | 耐心 | 内在 | 柔和",
        "upright": {
            "general": "真正的力量来自温柔的坚持。以柔克刚，用耐心而非暴力达成目标。",
            "love": "关系的深度承诺，或温柔的坚持修复裂痕。耐心是关键。",
            "career": "通过坚持和软实力成功，而非强硬。长期关系建设。",
            "wealth": "稳健增长，耐心投资。避免高风险投机。",
            "health": "通过温和疗法疗愈，如瑜伽、冥想。关注情绪健康。",
            "spiritual": "内在力量的觉醒，驯服本能而非压抑。慈悲的力量。"
        },
        "reversed": {
            "general": "软弱或压抑的愤怒，或暴力的控制。找到力量的平衡。",
            "love": "依赖或控制，恐惧失去导致的行为。建立自信。",
            "career": "被欺负或无法主张，或侵略性沟通。 assertiveness 训练。",
            "wealth": "恐惧驱动决策，或无力管理财务。寻求支持。",
            "health": "压抑情绪影响身体，或慢性疲劳。释放情绪。",
            "spiritual": "感到无力，或灵性自我。找回内在权威。"
        }
    },
    "隐者": {
        "icon": "🏔️",
        "number": "IX",
        "hebrew": "Yod",
        "planet": "水星",
        "element": "土",
        "keywords": "内省 | 独处 | 真理 | 指引",
        "upright": {
            "general": "退隐以寻求内在真理。答案在静默中，而非外界噪音。导师在内在。",
            "love": "独处期，或灵魂伴侣的寻找。先完整自己。",
            "career": "研究、写作或独立工作有利。避免社交消耗。",
            "wealth": "节省和规划，而非扩张。内在价值重估。",
            "health": "需要休息和恢复，或慢性问题需要深入检查。",
            "spiritual": "深度灵性 retreat，或内在导师的觉醒。记录洞见。"
        },
        "reversed": {
            "general": "孤立逃避，或拒绝帮助。也可能表示过早结束退隐。",
            "love": "孤立导致孤独，或拒绝关系。平衡独处与连接。",
            "career": "过度孤立错失机会，或拒绝合作。适度社交。",
            "wealth": "财务孤立，或拒绝专业建议。寻求帮助。",
            "health": "忽视健康问题，或自我诊断失误。寻求专业。",
            "spiritual": "灵性逃避现实，或孤独成瘾。整合内外。"
        }
    },
    "命运之轮": {
        "icon": "☸️",
        "number": "X",
        "hebrew": "Kaf",
        "planet": "木星",
        "element": "火",
        "keywords": "命运 | 转折 | 周期 | 机遇",
        "upright": {
            "general": "命运之轮转动，带来转折点。顺应变化而非抗拒，幸运在流动中。",
            "love": "关系进入新阶段，或意外相遇。顺应自然发展。",
            "career": "机会突然出现，或行业变化带来转机。保持开放。",
            "wealth": "意外之财，或投资转机。但也可能波动，保持弹性。",
            "health": "健康周期变化，或发现新疗法。顺应身体节奏。",
            "spiritual": "业力的显现，灵魂的进化跳跃。臣服于更大计划。"
        },
        "reversed": {
            "general": "抗拒改变，或厄运感。实际上可能是延迟的转机。",
            "love": "关系停滞，或错过机会。检查是否抗拒改变。",
            "career": "机会错失，或行业下行。准备下一个周期。",
            "wealth": "损失或延迟，或赌博失败。重建基础。",
            "health": "慢性问题，或忽视周期信号。耐心恢复。",
            "spiritual": "业力的挑战，或抗拒灵魂成长。面对课题。"
        }
    },
    "正义": {
        "icon": "⚖️",
        "number": "XI",
        "hebrew": "Lamed",
        "planet": "金星",
        "element": "风",
        "keywords": "公正 | 因果 | 责任 | 诚实",
        "upright": {
            "general": "因果法则运作，你收获所播种的。诚实面对自己，承担责任。",
            "love": "关系的清算，或承诺的兑现。公平和平衡是关键。",
            "career": "法律、咨询或调解有利。公正带来长期成功。",
            "wealth": "财务公正，或法律事务有利。诚实申报。",
            "health": "诊断明确，或需要面对健康真相。诚实面对身体。",
            "spiritual": "业力的平衡，灵魂的审计。清理过去。"
        },
        "reversed": {
            "general": "不公，或逃避责任。也可能是过度自责。找到平衡。",
            "love": "关系失衡，或指责游戏。承担责任而非指责。",
            "career": "职场不公，或法律问题。寻求正义或离开。",
            "wealth": "财务不公，或债务问题。面对现实制定计划。",
            "health": "忽视症状，或自我惩罚。宽恕自己。",
            "spiritual": "业力的逃避，或自我惩罚。释放内疚。"
        }
    },
    "倒吊人": {
        "icon": "🙃",
        "number": "XII",
        "hebrew": "Mem",
        "planet": "海王星",
        "element": "水",
        "keywords": "牺牲 | 等待 | 视角 | 臣服",
        "upright": {
            "general": "暂停行动，臣服于更大智慧。牺牲小我获得大我，新视角在放下后出现。",
            "love": "为关系牺牲，或需要空间重新审视。暂停带来清晰。",
            "career": "职业暂停，或项目延迟。利用时间反思和学习。",
            "wealth": "财务牺牲，或投资冻结。长期视角看暂时损失。",
            "health": "需要休息和恢复，或尝试非常规疗法。信任过程。",
            "spiritual": "神圣的暂停，通过臣服获得启迪。颠倒看世界。"
        },
        "reversed": {
            "general": "无谓牺牲，或抗拒必要的暂停。也可能是 martyrdom。",
            "love": "牺牲不被珍惜，或拖延决策。设定界限。",
            "career": "无效坚持，或错过机会。评估是否该行动。",
            "wealth": "无谓损失，或拖延处理财务。面对现实。",
            "health": "忽视需要休息的信号，或无效治疗。寻求第二意见。",
            "spiritual": "灵性逃避，或 martyrdom。健康的服务边界。"
        }
    },
    "死神": {
        "icon": "💀",
        "number": "XIII",
        "hebrew": "Nun",
        "planet": "冥王星",
        "element": "水",
        "keywords": "结束 | 转化 | 新生 | 放下",
        "upright": {
            "general": "必要的结束，为新开始腾出空间。转化是痛苦的，但是成长的唯一路径。",
            "love": "关系的结束，或深刻的转化。放手才能新生。",
            "career": "职业阶段的结束，或行业的消亡。准备转型。",
            "wealth": "财务模式的结束，或重大转变。接受损失，重建。",
            "health": "旧健康模式的死亡，或慢性问题的终结。新生开始。",
            "spiritual": "自我的死亡，灵性的重生。凤凰的灰烬。"
        },
        "reversed": {
            "general": "抗拒结束，或停滞的腐烂。放手才能流动。",
            "love": "无法放手，或关系的僵尸状态。勇敢结束。",
            "career": "停滞的职业，或恐惧改变。小死亡优于大死亡。",
            "wealth": "财务僵尸，或无法止损。接受现实。",
            "health": "忽视健康警告，或拒绝改变生活方式。面对真相。",
            "spiritual": "恐惧自我死亡，或灵性停滞。信任转化。"
        }
    },
    "节制": {
        "icon": "🏺",
        "number": "XIV",
        "hebrew": "Samekh",
        "planet": "木星",
        "element": "火",
        "keywords": "平衡 | 调和 | 耐心 | 中庸",
        "upright": {
            "general": "找到对立面的黄金中庸。炼金术在平衡中发生，耐心是美德。",
            "love": "关系的调和，或寻找平衡。避免极端。",
            "career": "多项目平衡，或跨领域整合。耐心带来和谐。",
            "wealth": "收支平衡，或多元投资。避免孤注一掷。",
            "health": "身心平衡，或整合疗法。 moderation 是关键。",
            "spiritual": "对立面的整合，找到神圣的中道。炼金术的完成。"
        },
        "reversed": {
            "general": "极端摇摆，或失衡。需要重新找到中心。",
            "love": "关系极端，或无法妥协。寻找中间地带。",
            "career": "过度工作，或项目失衡。重新优先排序。",
            "wealth": "财务极端，或投资失衡。多元化。",
            "health": "过度或不足，或忽视平衡。建立规律。",
            "spiritual": "灵性极端，或无法整合。 grounded 练习。"
        }
    },
    "恶魔": {
        "icon": "😈",
        "number": "XV",
        "hebrew": "Ayin",
        "planet": "土星",
        "element": "土",
        "keywords": "欲望 | 束缚 | 物质 | 阴影",
        "upright": {
            "general": "面对欲望和成瘾的模式。锁链是自加的，觉察是解脱的开始。",
            "love": "强烈的性吸引力，或依赖的关系。区分爱与成瘾。",
            "career": "高薪但束缚的工作，或权力游戏。评估代价。",
            "wealth": "物质成功，但财务束缚。检查债务和消费模式。",
            "health": "成瘾影响健康，或身体作为束缚。整体疗愈。",
            "spiritual": "阴影工作，面对内在恶魔。整合而非压抑。"
        },
        "reversed": {
            "general": "打破枷锁，或否认阴影。也可能是过度放纵。",
            "love": "解脱依赖关系，或打破成瘾。自由但孤独。",
            "career": "离开束缚工作，或打破职场潜规则。代价评估。",
            "wealth": "债务解脱，或财务独立。但可能损失物质舒适。",
            "health": "克服成瘾，或拒绝面对。诚实面对。",
            "spiritual": "阴影的整合，或灵性的物质主义。找到平衡。"
        }
    },
    "塔": {
        "icon": "🌩️",
        "number": "XVI",
        "hebrew": "Pe",
        "planet": "火星",
        "element": "火",
        "keywords": "突变 | 觉醒 | 破坏 | 真相",
        "upright": {
            "general": "突然的变化，虚假结构的崩塌。虽然痛苦，但这是必要的觉醒。",
            "love": "关系的突变，或真相的揭露。建立在谎言上的崩塌。",
            "career": "突然的失业，或公司变动。旧结构的必要死亡。",
            "wealth": "突然的损失，或投资崩溃。重建更真实的基础。",
            "health": "急性危机，或诊断的震惊。但也带来真正的疗愈。",
            "spiritual": "自我的崩塌，灵性的闪电。在废墟中找到真实。"
        },
        "reversed": {
            "general": "逃避必要的改变，或内在的动荡。避免外显的危机。",
            "love": "关系中的紧张，或避免面对真相。勇敢沟通。",
            "career": "避免必要的改变，或内在的危机。主动变革。",
            "wealth": "避免财务现实，或缓慢的崩溃。面对现实。",
            "health": "忽视警告信号，或慢性危机。预防优于治疗。",
            "spiritual": "灵性的傲慢，或避免自我死亡。谦卑。"
        }
    },
    "星星": {
        "icon": "⭐",
        "number": "XVII",
        "hebrew": "Tsade",
        "planet": "天王星",
        "element": "风",
        "keywords": "希望 | 灵感 | 宁静 | 疗愈",
        "upright": {
            "general": "黑暗后的希望，灵魂的疗愈。信任宇宙的善意，愿景正在显化。",
            "love": "疗愈后的新关系，或关系的深化。希望和信任恢复。",
            "career": "灵感项目，或梦想职业。跟随愿景而非金钱。",
            "wealth": "希望恢复，或意外帮助。感恩和分享。",
            "health": "疗愈的希望，或新疗法有效。积极心态加速恢复。",
            "spiritual": "与源头的重新连接，神圣的指引。相信直觉。"
        },
        "reversed": {
            "general": "绝望，或失去信心。也可能是过度理想化。",
            "love": "失去希望，或理想化伴侣。现实检查。",
            "career": "梦想破灭，或缺乏灵感。重新连接初心。",
            "wealth": "绝望，或财务理想化。务实计划。",
            "health": "失去希望影响疗愈，或拒绝治疗。寻求支持。",
            "spiritual": "与源头断开，或灵性逃避。 grounded 行动。"
        }
    },
    "月亮": {
        "icon": "🌕",
        "number": "XVIII",
        "hebrew": "Qof",
        "planet": "月亮",
        "element": "水",
        "keywords": "幻象 | 恐惧 | 直觉 | 潜意识",
        "upright": {
            "general": "潜意识的浮现，直觉增强。区分幻象与真实，穿越恐惧的迷雾。",
            "love": "潜意识的关系模式，或秘密。直觉告诉你真相。",
            "career": "隐藏的职场动态，或创意项目。信任直觉。",
            "wealth": "隐藏的财务因素，或直觉的投资。研究但信任感觉。",
            "health": "潜意识影响健康，或梦境的讯息。整体健康观。",
            "spiritual": "灵性觉醒的混乱期，面对阴影。记录梦境。"
        },
        "reversed": {
            "general": "恐惧消散，或真相浮现。也可能是更深的欺骗。",
            "love": "秘密暴露，或恐惧释放。清晰带来自由。",
            "career": "真相大白，或直觉错误。理性评估。",
            "wealth": "财务清晰，或骗局暴露。面对现实。",
            "health": "诊断明确，或恐惧释放。积极治疗。",
            "spiritual": "穿越迷雾，或灵性幻觉。 grounded 验证。"
        }
    },
    "太阳": {
        "icon": "☀️",
        "number": "XIX",
        "hebrew": "Resh",
        "planet": "太阳",
        "element": "火",
        "keywords": "成功 | 喜悦 | 活力 | 真理",
        "upright": {
            "general": "成功的巅峰，喜悦的绽放。真实的自我照耀，宇宙的祝福。",
            "love": "关系的黄金期，或遇到真爱。快乐和真实。",
            "career": "职业成功，或项目的完成。认可和奖励。",
            "wealth": "财务成功，或投资的回报。享受成果。",
            "health": "健康的巅峰，或疾病的痊愈。活力和生命力。",
            "spiritual": "与源头的直接连接，意识的觉醒。内在的太阳。"
        },
        "reversed": {
            "general": "暂时的阴霾，或过度乐观。也可能是自我的膨胀。",
            "love": "表面的快乐，或自我的冲突。真实沟通。",
            "career": "延迟的成功，或骄傲导致问题。谦卑。",
            "wealth": "延迟的回报，或过度消费。规划未来。",
            "health": "暂时的低落，或忽视小问题。预防性护理。",
            "spiritual": "灵性自我，或表面的快乐。深度连接。"
        }
    },
    "审判": {
        "icon": "📯",
        "number": "XX",
        "hebrew": "Shin",
        "planet": "冥王星",
        "element": "火",
        "keywords": "重生 | 觉醒 | 评价 | 清算",
        "upright": {
            "general": "重生的召唤，过去的清算。回应灵魂的呼唤，新生活开始。",
            "love": "关系的重生，或旧情复燃。宽恕和新的开始。",
            "career": "职业的重生，或召唤新方向。跟随内心的呼唤。",
            "wealth": "财务的重生，或遗产。清算过去，开始新章。",
            "health": "健康的重生，或生活方式的改变。响应身体的呼唤。",
            "spiritual": "灵性的重生，觉醒的时刻。回应更高的召唤。"
        },
        "reversed": {
            "general": "拒绝召唤，或逃避评价。也可能是过早的评判。",
            "love": "无法宽恕，或拒绝新开始。放下过去。",
            "career": "拒绝改变，或职业停滞。评估是否该响应。",
            "wealth": "财务停滞，或拒绝面对。清算债务。",
            "health": "忽视健康呼唤，或拒绝改变。面对真相。",
            "spiritual": "拒绝觉醒，或自我评判。宽恕自己。"
        }
    },
    "世界": {
        "icon": "🌍",
        "number": "XXI",
        "hebrew": "Tav",
        "planet": "土星",
        "element": "土",
        "keywords": "完成 | 圆满 | 成就 | 整合",
        "upright": {
            "general": "伟大的完成，周期的闭合。整合所有经验，准备新的螺旋。",
            "love": "关系的圆满，或单身的完整。自我完整带来关系。",
            "career": "职业的巅峰，或项目的完美完成。认可和成就。",
            "wealth": "财务的圆满，或目标的达成。享受和分享。",
            "health": "健康的圆满，或疗愈的完成。整体健康。",
            "spiritual": "个体化的完成，与宇宙的合一。准备下一个周期。"
        },
        "reversed": {
            "general": "未完成，或延迟的闭合。也可能是完美主义。",
            "love": "关系的不完整，或依赖。先完整自己。",
            "career": "项目延迟，或完美主义。完成优于完美。",
            "wealth": "目标未达成，或财务不完整。重新评估。",
            "health": "慢性问题，或忽视整体健康。综合疗法。",
            "spiritual": "灵性未完成，或逃避闭合。面对最后的课题。"
        }
    }
}

# 问题类型映射
QUESTION_TYPES = {
    "综合": "general",
    "感情": "love", 
    "事业": "career",
    "财富": "wealth",
    "健康": "health",
    "灵性": "spiritual"
}

# 页面样式
st.markdown("""
<style>
    .main { 
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #e0e0e0;
    }
    .stApp { background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%); }
    .title-text {
        text-align: center;
        background: linear-gradient(45deg, #ffd700, #ffed4e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5em;
        font-weight: bold;
    }
    .card-container {
        background: linear-gradient(145deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid rgba(255, 215, 0, 0.2);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
    }
    .card-header {
        display: flex;
        align-items: center;
        margin-bottom: 15px;
        border-bottom: 1px solid rgba(255, 215, 0, 0.3);
        padding-bottom: 10px;
    }
    .card-icon { font-size: 2.5em; margin-right: 15px; }
    .card-title { color: #ffd700; font-size: 1.3em; font-weight: bold; margin: 0; }
    .position-tag {
        background: rgba(255, 215, 0, 0.1);
        color: #ffd700;
        padding: 3px 10px;
        border-radius: 12px;
        font-size: 0.85em;
        margin-left: 10px;
    }
    .meaning-box {
        background: rgba(0, 0, 0, 0.2);
        border-left: 4px solid #ffd700;
        padding: 15px;
        margin: 10px 0;
        border-radius: 0 8px 8px 0;
    }
    .upright { border-left-color: #90EE90; }
    .reversed { border-left-color: #ff6b6b; }
    .meta-row {
        display: flex;
        gap: 15px;
        margin: 10px 0;
        font-size: 0.9em;
        color: #a0a0c0;
    }
    .meta-tag {
        background: rgba(138, 43, 226, 0.15);
        padding: 4px 12px;
        border-radius: 15px;
        border: 1px solid rgba(138, 43, 226, 0.3);
    }
    .oracle-box {
        background: linear-gradient(145deg, #2d1b4e 0%, #1a1a2e 100%);
        border: 1px solid rgba(255, 215, 0, 0.3);
        border-radius: 15px;
        padding: 25px;
        margin: 20px 0;
        text-align: center;
    }
    .stButton>button {
        background: linear-gradient(45deg, #ffd700, #ffed4e);
        color: #1a1a2e;
        font-weight: bold;
        border-radius: 25px;
        padding: 15px 30px;
        width: 100%;
        font-size: 1.1em;
        border: none;
    }
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.5), transparent);
        margin: 30px 0;
    }
    .question-type {
        background: rgba(138, 43, 226, 0.1);
        border: 1px solid rgba(138, 43, 226, 0.3);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# 侧边栏
with st.sidebar:
    st.markdown("### 🌙 阿卡西档案")
    today = datetime.now()
    moon_phase = ["🌑 新月", "🌒 峨眉月", "🌓 上弦月", "🌔 盈凸月", 
                  "🌕 满月", "🌖 亏凸月", "🌗 下弦月", "🌘 残月"][(today.day % 8)]
    
    st.write(f"**📅 日期**：{today.strftime('%Y年%m月%d日')}")
    st.write(f"**🌙 月相**：{moon_phase}")
    st.write(f"**📆 星期**：{['周一','周二','周三','周四','周五','周六','周日'][today.weekday()]}")
    
    st.divider()
    st.markdown("### 📚 塔罗智慧")
    
    with st.expander("大阿卡纳之旅"):
        st.write("""
        **0-7**：意识的外在发展（愚人→战车）  
        **8-14**：意识的内在转化（力量→节制）  
        **15-21**：灵魂的整合超越（恶魔→世界）
        """)
    
    with st.expander("四元素"):
        st.write("""
        🔥 **火**（权杖）：意志、行动、创造、激情  
        💧 **水**（圣杯）：情感、直觉、关系、潜意识  
        🌬️ **风**（宝剑）：思想、沟通、冲突、清晰  
        🌍 **土**（星币）：物质、身体、资源、稳定
        """)
    
    with st.expander("行星对应"):
        st.write("""
        愚人-天王星 | 魔术师-水星 | 女祭司-月亮  
        皇后-金星 | 皇帝-火星 | 教皇-木星  
        恋人-水星 | 战车-月亮 | 力量-太阳  
        隐者-水星 | 命运之轮-木星 | 正义-金星  
        倒吊人-海王星 | 死神-冥王星 | 节制-木星  
        恶魔-土星 | 塔-火星 | 星星-天王星  
        月亮-月亮 | 太阳-太阳 | 审判-冥王星  
        世界-土星
        """)
    
    st.divider()
    st.caption("仅供灵性探索与娱乐参考")

# 主页面
st.markdown('<p class="title-text">🔮 阿卡西塔罗秘典</p>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #b8b8d1; font-style: italic;">"As above, so below. As within, so without."</p>', unsafe_allow_html=True)

# 输入区域
col1, col2 = st.columns([2, 1])

with col1:
    question = st.text_input(
        "✨ 在星光照耀下，清晰表述你的问题",
        placeholder="例如：我当前灵魂成长的课题是什么？这段关系的发展方向？事业转型的最佳时机？",
        key="question"
    )

with col2:
    question_type = st.selectbox(
        "🎯 问题类型（用于精准解读）",
        list(QUESTION_TYPES.keys()),
        index=0
    )

# 牌阵选择
spread_cols = st.columns(2)
with spread_cols[0]:
    spread = st.selectbox("🎴 选择神圣牌阵", [
        "单张神谕 - 当下核心指引",
        "时间之轮 - 过去/现在/未来", 
        "灵魂三角 - 身/心/灵整合",
        "关系之镜 - 双方能量与建议",
        "凯尔特十字 - 完整生命全景"
    ])

with spread_cols[1]:
    allow_reversed = st.checkbox("✨ 允许逆位牌", value=True, 
                                help="逆位显示能量阻塞、延迟或需要内化的课题")
    show_details = st.checkbox("📖 显示完整解读", value=True,
                              help="包含关键词、行星、元素等神秘学对应")

# 牌阵定义
SPREADS = {
    "单张神谕 - 当下核心指引": {
        "positions": ["灵魂当下的最高指引"],
        "description": "抽取一张牌，获取此刻最需要的宇宙讯息"
    },
    "时间之轮 - 过去/现在/未来": {
        "positions": ["🕰️ 根源·过去（已形成的业力）", "⚡ 显化·现在（当下的能量）", "🔮 趋势·未来（可能的方向）"],
        "description": "探索时间线上的因果链条，理解当下处境的来源与去向"
    },
    "灵魂三角 - 身/心/灵整合": {
        "positions": ["🏃 身体·行动（物质层面的状况）", "💭 心智·情感（心理层面的状态）", "✨ 精神·灵性（灵魂层面的指引）"],
        "description": "映射存在的三个层面，找到整合与疗愈的路径"
    },
    "关系之镜 - 双方能量与建议": {
        "positions": ["👤 你的能量与视角", "👥 对方的能量与状态", "💞 关系的本质与课题", "🌟 发展的建议与指引"],
        "description": "洞察人际关系的动态，找到和谐与共生的钥匙"
    },
    "凯尔特十字 - 完整生命全景": {
        "positions": [
            "⚡ 核心课题（当前焦点）",
            "🌊 穿越挑战（阻碍或助力）",
            "🌱 根源基础（过去的影响）",
            "🕰️ 近期过去（正在消散的能量）",
            "🔮 可能未来（当下的趋势）",
            "👁️ 自我态度（你的认知与反应）",
            "🌍 环境影响（外部情境）",
            "❤️ 希望恐惧（深层动机）",
            "🙏 他人视角（周围人的看法）",
            "🌟 最终结果（整合的启示）"
        ],
        "description": "最完整的塔罗牌阵，提供生命课题的全景扫描"
    }
}

# 抽牌按钮
if st.button("🌟 开启阿卡西记录 · 接收神圣指引", type="primary"):
    if not question:
        question = "灵魂当下的最高指引"
    
    selected_spread = SPREADS[spread]
    
    # 仪式信息
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # 使用单引号包裹HTML，避免引号冲突
    ritual_html = f'''
    <div style="text-align: center; color: #b8b8d1; margin-bottom: 25px;">
        <p style="font-size: 1.1em;">🕯️ <strong>占卜时刻</strong>：{datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
        <p style="font-size: 1.2em; color: #ffd700; margin: 10px 0;">🙏 <strong>求问者意念</strong>：「{question}」</p>
        <p style="font-size: 0.95em;">🔮 <strong>启用牌阵</strong>：{spread} | 🎯 <strong>解读维度</strong>：{question_type}</p>
        <p style="font-size: 0.85em; color: #888; margin-top: 10px;">{selected_spread['description']}</p>
    </div>
    '''
    st.markdown(ritual_html, unsafe_allow_html=True)
    
    # 抽牌
    positions = selected_spread['positions']
    cards = random.sample(list(TAROT_CARDS.items()), len(positions))
    
    # 显示牌面
    cols = st.columns(min(len(positions), 4))
    
    for idx, (col, (card_name, card), position) in enumerate(zip(cols * ((len(positions)//4)+1), cards, positions)):
        if idx >= len(positions):
            break
        
        is_reversed = allow_reversed and random.random() < 0.3
        q_type = QUESTION_TYPES[question_type]
        meaning = card['reversed'][q_type] if is_reversed else card['upright'][q_type]
        position_label = "逆位 · 阴影面" if is_reversed else "正位 · 光明面"
        color = "#ff6b6b" if is_reversed else "#90EE90"
        
        with col:
            # 使用单引号包裹HTML
            card_html = f'''
                <div class="card-container">
                    <div class="card-header">
                        <span class="card-icon">{card['icon']}</span>
                        <div>
                            <p class="card-title">{card_name} <span style="font-size:0.6em;">({card['number']})</span></p>
                            <p style="margin:0; color:#aaa; font-size:0.85em;">{position}</p>
                        </div>
                    </div>
            '''
            
            if show_details:
                card_html += f'''
                    <div class="meta-row">
                        <span class="meta-tag">🪐 {card['planet']}</span>
                        <span class="meta-tag">{card['element']}</span>
                        <span class="meta-tag">🔤 {card['hebrew']}</span>
                    </div>
                    <p style="color:#888; font-size:0.85em; margin:5px 0;">✨ {card['keywords']}</p>
                '''
            
            card_html += f'''
                    <div class="meaning-box {'reversed' if is_reversed else 'upright'}">
                        <p style="margin:0 0 8px 0; color:{color}; font-weight:bold; font-size:0.95em;">
                            {position_label}
                        </p>
                        <p style="margin:0; line-height:1.7; font-size:0.95em;">{meaning}</p>
                    </div>
                </div>
            '''
            
            st.markdown(card_html, unsafe_allow_html=True)
    
    # 综合神谕
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("### 🕯️ 阿卡西神谕 · 综合指引")
    
    # 计算能量
    elements = [card['element'] for _, card in cards]
    dominant = max(set(elements), key=elements.count)
    
    element_guide = {
        "火": "🔥 意志与行动：这是采取主动、展现领导力的时期",
        "水": "💧 情感与直觉：倾听感受，允许情绪流动和疗愈",
        "风": "🌬️ 思想与沟通：清晰表达，学习新知，建立连接",
        "土": "🌍 物质与稳定：扎根现实，建立持久基础"
    }
    
    # 使用单引号包裹HTML，避免引号冲突
    oracle_text = f'''
    <div class="oracle-box">
        <p style="font-size: 1.2em; color: #ffd700; margin-bottom: 20px;">
            ✨ 主导元素：{dominant} · {element_guide[dominant]}
        </p>
        
        <div style="text-align: left; line-height: 2; font-size: 1.05em;">
            <p><strong>🎴 牌阵启示：</strong></p>
            <p>亲爱的求问者，牌面显示你正处于<strong>{cards[-1][0]}</strong>的能量周期。
            这是灵魂旅程中关于{cards[-1][1]['keywords'].split('|')[0].strip()}的重要阶段。</p>
            
            <p><strong>🌟 针对你的问题「{question}」：</strong></p>
            <p>当前的核心课题是{cards[0][1]['upright'][q_type][:20] if not is_reversed else cards[0][1]['reversed'][q_type][:20]}...
            建议你关注{cards[-1][1]['keywords'].split('|')[-1].strip()}的面向。</p>
            
            <p style="margin-top: 20px; font-style: italic; color: #b8b8d1;">
                💫 记住：塔罗不是命运的判决，而是<strong style="color:#ffd700;">灵魂镜子的映照</strong>。
                你有自由意志去接纳、转化或超越这个能量模式。愿星辰指引你的道路。🌙
            </p>
        </div>
    </div>
    '''
    
    st.markdown(oracle_text, unsafe_allow_html=True)
    
    # 行动建议
    with st.expander("📋 具体行动建议"):
        st.write(f"""
        **即时行动（今天可以做）：**
        - 冥想或记录关于「{question[:10]}...」的感受
        - 观察今天遇到的{cards[0][1]['element']}元素相关事件（{"火：主动行动/热情的人" if cards[0][1]['element']=='火' else "水：情绪流动/梦境" if cards[0][1]['element']=='水' else "风：沟通/新信息" if cards[0][1]['element']=='风' else "土：身体感受/物质细节"}）
        
        **短期调整（本周）：**
        - 关注{cards[1][0] if len(cards)>1 else '内在'}的能量，避免其逆位状态（{cards[1][1]['keywords'].split('|')[1].strip() if len(cards)>1 else '极端'}）的极端表达
        
        **长期成长（本月）：**
        - 整合{cards[-1][0]}的课题，发展{cards[-1][1]['keywords'].split('|')[0].strip()}的品质
        """)

# 页脚
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<p style="text-align: center; color: #666; font-size: 0.9em;">
    🔮 阿卡西塔罗秘典 v2.0 | 22张大阿卡纳完整解读 | 愿你在星辰中找到归途 🌙
</p>
""", unsafe_allow_html=True)