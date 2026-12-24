from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION

OUT = r"校园搭子_商学院复古社群小程序_PRD.docx"

def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_cell_text(cell, text, bold=False, color='202124', size=9.5):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(str(text))
    r.bold = bold
    r.font.name = 'Microsoft YaHei'
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def set_cell_margins(cell, top=80, start=100, bottom=80, end=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn(f'w:{m}'))
        if node is None:
            node = OxmlElement(f'w:{m}')
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')

def table(doc, headers, rows, widths=None, font_size=9.2):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        set_cell_text(c, h, bold=True, color='000000', size=font_size)
        set_cell_shading(c, 'E7D8BE')
        set_cell_margins(c)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            set_cell_text(cells[i], val, size=font_size)
            set_cell_margins(cells[i])
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return t

def bullet(doc, text, level=0):
    p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    p.add_run(text)
    return p

def number(doc, text):
    p = doc.add_paragraph(style='List Number')
    p.add_run(text)
    return p

doc = Document()
sec = doc.sections[0]
sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(1.8); sec.left_margin = Cm(1.8); sec.right_margin = Cm(1.8)

styles = doc.styles
for name in ['Normal','Body Text','List Bullet','List Bullet 2','List Number']:
    st = styles[name]
    st.font.name = 'Microsoft YaHei'; st._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    st.font.size = Pt(10.5); st.font.color.rgb = RGBColor(32,33,36)
    st.paragraph_format.space_after = Pt(5)
for name, size in [('Title',22),('Heading 1',15),('Heading 2',12)]:
    st = styles[name]
    st.font.name = 'Microsoft YaHei'; st._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    st.font.size = Pt(size); st.font.bold = True; st.font.color.rgb = RGBColor(0,0,0)
    st.paragraph_format.space_before = Pt(12 if name != 'Title' else 0); st.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('PRODUCT REQUIREMENTS DOCUMENT'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(9); r.font.color.rgb=RGBColor(112,88,55)
p = doc.add_paragraph(style='Title'); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run('校园搭子商学院复古社群小程序')
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run('面向商学院内部的校园服务与兴趣社群产品需求文档').italic = True
doc.add_paragraph()

table(doc, ['项目字段','内容','项目字段','内容'], [
    ('文档状态','规划稿','产品版本','V1.0'),
    ('产品名称','校园搭子·商学院复古社群小程序','计划版本','V1.0 首发版本'),
    ('产品定位','商学院内部校园服务与社群连接平台','文档范围','产品目标、功能范围、运营边界和实施计划'),
    ('主要用户','商学院在校学生、社团负责人、校园商家、平台管理员','产品形态','微信小程序 + 管理后台 + 云端服务'),
    ('核心价值','用校园身份建立可信连接，用复古主题降低使用门槛和记忆成本','首发范围','商学院内部试点，后续再考虑扩展至全校'),
    ('当前基础','已有校园服务原型和页面结构','技术原则','先完成可用闭环，再逐步接入实名、支付、地图和消息能力'),
], widths=[2.1,5.1,2.1,5.1])

doc.add_heading('一、产品简介', level=1)
doc.add_paragraph('校园搭子是一个面向商学院内部的校园服务与社群小程序。产品以“古代商学院市井”为统一主题，将求职、跑腿、闲聊、约饭、团购、找搭子、二手交易和通讯录等真实校园需求，包装成用户容易记忆的古风入口。')
doc.add_paragraph('V1.0 的重点不是一次性覆盖所有校园服务，而是先在商学院内部建立可信的用户身份、内容发布、互动沟通和线下履约闭环。产品首页展示核心入口，二级页面使用现代副标题解释功能，保证趣味性和可理解性同时成立。')

doc.add_heading('二、项目背景与项目价值', level=1)
doc.add_heading('2.1 现有校园场景的问题', level=2)
for x in ['商学院内部的信息分散在微信群、朋友圈和临时群聊中，求职、活动、二手和互助信息难以持续沉淀。','学生有找工作、找搭子、找人帮忙、约饭和交换物品等需求，但缺少以本院身份为基础的可信入口。','普通校园服务平台容易出现功能堆叠，用户记不住入口，也难以形成具有商学院特色的产品认知。','涉及兼职、交易、跑腿和用户生成内容时，需要明确身份认证、举报审核、隐私保护和线下交接边界。']:
    bullet(doc, x)
doc.add_heading('2.2 项目价值', level=2)
table(doc, ['价值对象','当前痛点','产品提供的价值'], [
    ('学生','信息分散，找到可靠同学和服务的成本高','以商学院身份为基础，提供统一入口和可搜索的校园服务'),
    ('社团与班级','活动发布后难以持续触达，成员管理依赖群聊','通过英雄帖、门派和邸报沉淀活动与组织信息'),
    ('校园商家','难以精准触达商学院学生，优惠传播依赖个人转发','通过瓦市、拼一刀和商家合作专区进行定向触达'),
    ('平台运营者','缺少内容审核、用户反馈和数据看板','提供后台审核、举报处理、商家管理和运营数据能力'),
], widths=[2.5,5.0,6.8])

doc.add_heading('三、目标用户与使用场景', level=1)
doc.add_heading('3.1 目标用户', level=2)
table(doc, ['用户类型','主要需求','典型行为'], [
    ('普通学生','找工作、找搭子、约饭、买卖闲置、获取院内信息','浏览、搜索、发布、评论、私聊、报名或下单'),
    ('求职学生','获取实习、兼职和校招信息，寻找内推或经验分享','查看岗位、收藏、投递意向、联系发布者'),
    ('活动/社团负责人','发布活动、招募成员、组织报名和通知','创建英雄帖、管理报名、发布公告'),
    ('校园商家/合作方','发布优惠、参与团购、承接服务','提交商家资料、发布商品、处理核销'),
    ('平台管理员','维护身份、内容、交易和运营秩序','审核、举报处理、封禁、数据分析和配置'),
], widths=[3.0,6.0,5.3])
doc.add_heading('3.2 主要使用场景', level=2)
for x in ['学生进入小程序，完成商学院身份认证后，在首页浏览“今日邸报”和各功能入口。','学生在“找东家”查看实习、兼职和校招信息，收藏岗位或联系发布者。','学生在“镖局”发布代取快递、代办、搬运等任务，双方确认报酬和交接地点。','学生在“茶话会”发帖交流，在“找搭子”按学习、运动、活动和兴趣寻找同伴。','学生在“瓦市”查看餐饮活动，在“拼一刀”参与团购，在“典当行”进行二手闲置发布和交换。','管理员对用户、帖子、任务、商品和商家进行审核，并处理举报和争议。']:
    number(doc, x)

doc.add_heading('四、产品定位与版本目标', level=1)
doc.add_heading('4.1 产品定位', level=2)
doc.add_paragraph('校园搭子是一款商学院内部的可信校园社群工具。它用“复古市井”作为表达层，用校园身份、内容审核和任务履约作为基础层，让学生在一个熟悉的学院范围内完成信息获取、关系连接和轻量交易。')
doc.add_heading('4.2 V1.0 产品目标', level=2)
for x in ['完成商学院学生身份认证和基础用户资料，建立可信的院内使用范围。','完成内容发布、搜索、收藏、评论、私聊和举报等社区基础闭环。','优先上线找东家、镖局、茶话会、找搭子、典当行和通讯录六个高频入口。','预留瓦市、拼一刀、异次元入口和实时配送等扩展能力，但不在首版承诺完整商业闭环。','建立管理员审核和运营机制，确保违规内容、虚假岗位和交易纠纷可追踪、可处理。']:
    bullet(doc, x)
doc.add_heading('4.3 产品边界', level=2)
table(doc, ['纳入 V1.0','暂不纳入 V1.0'], [
    ('商学院身份认证、个人资料和通讯录','复杂的在线支付、担保交易和分账'),
    ('岗位、任务、帖子、搭子、二手信息发布与浏览','快递公司官方实时轨迹和骑手实时定位'),
    ('评论、收藏、私聊、举报和管理员审核','开放给全校或校外用户的跨校社交'),
    ('活动/团购的报名或意向登记','自动接入所有外部商家和招聘平台 API'),
], widths=[7.0,7.3])

doc.add_heading('五、产品信息架构', level=1)
doc.add_paragraph('产品统一采用“古风主名称 + 现代功能副标题”的展示方式。例如“镖局｜校园跑腿”“典当行｜二手闲置”。古风名称负责形成记忆点，现代副标题负责降低理解成本。')
table(doc, ['入口名称','现代副标题','核心功能','优先级'], [
    ('邸报','校园资讯','商学院通知、活动预告、重要信息和精选内容','P0'),
    ('找东家','求职招聘','实习、兼职、校招、内推和求职经验','P0'),
    ('镖局','校园跑腿','代取快递、代办、搬运、临时互助任务','P0'),
    ('茶话会','校园讨论','帖子、评论、话题、匿名讨论和问答','P0'),
    ('悬赏令','悬赏任务','有明确报酬的任务发布、接单和状态管理','P1'),
    ('互换人生','交换体验','技能、课程、物品或生活体验的互换发布','P1'),
    ('瓦市','啤酒吃饭','约饭、餐饮优惠、商家活动和到店信息','P1'),
    ('拼一刀','团购拼单','团购商品、拼单进度、报名和结果通知','P1'),
    ('找搭子','兴趣匹配','学习、运动、考证、活动、旅行等搭子匹配','P0'),
    ('典当行','二手闲置','二手物品发布、搜索、收藏和交换意向','P0'),
    ('龙虎榜','通讯录','院内用户、班级、组织和公开联系方式','P0'),
    ('异次元入口','二次元与装扮','头像、装扮、兴趣身份和轻互动玩法','P2'),
    ('掌柜信箱','意见反馈','反馈、建议、功能投票和问题申诉','P0'),
], widths=[2.4,3.0,7.3,1.6], font_size=8.8)

doc.add_heading('六、核心功能需求', level=1)
doc.add_heading('6.1 账号与身份认证', level=2)
table(doc, ['功能','需求描述','验收标准','优先级'], [
    ('微信登录','使用微信登录建立平台账号，首次登录补充昵称、头像和基本资料','登录成功后进入资料完善流程，重复登录不重复创建账号','P0'),
    ('商学院认证','支持学校/学院、年级、班级等信息；可按实际条件接入校园邮箱、学生证或人工审核','未认证用户只能浏览公开内容，发布和私聊需完成认证','P0'),
    ('隐私设置','用户可控制手机号、微信号、班级等字段是否公开','未授权的敏感字段不出现在公开资料和通讯录','P0'),
], widths=[2.3,6.2,5.5,1.4], font_size=8.8)
doc.add_heading('6.2 内容和服务发布', level=2)
table(doc, ['模块','发布字段','关键流程','异常处理'], [
    ('找东家','岗位名称、公司/组织、地点、薪资、时间、要求、联系方式','发布→审核→展示→收藏/联系→关闭','岗位过期自动提醒；举报后进入审核'),
    ('镖局/悬赏令','任务类型、时间、地点、报酬、说明、交接方式','发布→接单/确认→进行中→完成→评价','双方取消、超时未确认、争议提交管理员'),
    ('茶话会','标题、正文、图片、话题、是否匿名','发布→审核→评论/点赞/举报','敏感词拦截，违规内容下架并记录'),
    ('典当行','物品图片、名称、新旧程度、价格、地点、联系方式','发布→浏览→沟通→线下验货→完成','提醒公共场所交接，禁止违禁品'),
    ('找搭子','搭子类型、时间、地点、兴趣标签、期望人数','发布→报名/匹配→私聊确认','支持屏蔽和举报，默认不公开敏感联系方式'),
], widths=[2.3,5.3,5.3,2.5], font_size=8.6)
doc.add_heading('6.3 互动与消息', level=2)
for x in ['内容互动：点赞、评论、收藏、分享和举报。','私聊：经过身份认证的用户可以发起私聊，支持删除、拉黑和举报。','状态通知：任务接单、岗位关闭、活动报名、团购进度和审核结果通过站内消息通知。','搜索筛选：支持按关键词、分类、时间、地点、价格和状态筛选。']:
    bullet(doc, x)
doc.add_heading('6.4 管理后台', level=2)
table(doc, ['后台模块','主要能力'], [
    ('用户管理','用户查询、认证审核、状态管理、拉黑/解封、投诉记录'),
    ('内容审核','帖子、岗位、任务、二手、搭子和评论的审核、下架、批量处理'),
    ('商家管理','商家资料审核、优惠内容管理、合作状态和核销数据'),
    ('运营配置','首页入口、公告、推荐内容、话题、banner和活动配置'),
    ('数据看板','新增用户、认证率、发布量、互动量、任务完成率、举报处理时效'),
], widths=[3.2,12.0], font_size=9.0)

doc.add_heading('七、系统角色与边界', level=1)
table(doc, ['角色','主要职责','权限边界'], [
    ('普通学生','浏览、发布、互动、接单、报名','只能管理自己的内容和订单，不能查看他人隐私字段'),
    ('认证学生','在普通学生权限基础上参与任务和私聊','认证信息只用于平台判断，不默认公开证件材料'),
    ('组织/社团负责人','发布活动、管理报名和组织信息','只能管理本人创建的组织和活动'),
    ('商家','提交资料、发布优惠和处理合作内容','未经审核不得对全体用户展示商业信息'),
    ('管理员','审核、处理举报、配置运营内容和查看数据','所有高风险操作留存日志，重要操作需要二次确认'),
], widths=[3.0,5.6,6.6], font_size=8.8)
doc.add_paragraph('系统原则：平台只提供信息撮合、内容展示和状态记录，不替代学校、招聘方、商家或交易双方承担线下服务责任。涉及岗位、交易、跑腿和线下见面时，页面需要展示风险提示和公共场所交接建议。')

doc.add_heading('八、关键指标与验收标准', level=1)
table(doc, ['指标','定义','V1.0 目标','用途'], [
    ('认证完成率','完成学院身份认证的注册用户 / 注册用户','≥70%','判断院内社区是否具备可信基础'),
    ('首周留存率','注册后第 7 天仍有访问行为的用户占比','≥25%','判断首页入口和内容是否有持续吸引力'),
    ('内容发布成功率','提交后通过审核并正常展示的内容 / 提交内容','≥90%','监控发布流程和审核规则'),
    ('互动率','产生点赞、评论、收藏或私聊的活跃用户 / 活跃用户','≥30%','判断社区是否形成交流'),
    ('任务完成率','状态为已完成的任务 / 已接单任务','≥80%','判断镖局和悬赏令的履约效果'),
    ('举报处理时效','从举报提交到首次处理的平均时间','工作日 24 小时内','控制社区风险'),
], widths=[3.2,6.0,2.6,3.4], font_size=8.8)

doc.add_heading('九、运营方案与实施路径', level=1)
doc.add_heading('9.1 冷启动运营', level=2)
for x in ['先邀请商学院班委、社团负责人和学生骨干成为种子用户，确保首批内容有供给。','围绕开学、招聘季、考试周和毕业季设置主题活动，让找东家、找搭子和茶话会有明确使用理由。','与少量校内餐饮、打印、快递和活动商家合作，优先验证瓦市和拼一刀的需求。','通过“每日邸报”和精选内容维持首页更新，避免用户进入后看不到有效信息。']:
    number(doc, x)
doc.add_heading('9.2 实施阶段', level=2)
table(doc, ['阶段','重点工作','交付结果'], [
    ('阶段一：基础闭环','微信登录、身份认证、首页、找东家、茶话会、找搭子、典当行','可供商学院内部试用的最小版本'),
    ('阶段二：互助与组织','镖局、悬赏令、门派/活动、龙虎榜、消息和举报','形成内容发布与互动闭环'),
    ('阶段三：商业合作','瓦市、拼一刀、商家后台、优惠核销','验证商家合作和团购场景'),
    ('阶段四：特色玩法','互换人生、异次元入口、积分、勋章和个性化装扮','增强产品记忆点和长期活跃'),
], widths=[3.0,7.0,5.2], font_size=8.8)

doc.add_heading('十、风险与应对方案', level=1)
table(doc, ['风险','可能影响','应对方式'], [
    ('虚假岗位或诈骗','学生财产和个人信息受损','岗位发布审核、风险提示、举报入口、限制外部联系方式直出'),
    ('匿名内容失控','骚扰、诽谤和不当内容增加','匿名只隐藏展示身份，后台保留必要追溯信息；敏感词和人工复核并行'),
    ('跑腿和线下交易纠纷','平台责任和用户体验风险','明确平台规则，记录接单/完成状态，建议公共场所交接，不代替合同和支付担保'),
    ('用户不足导致内容空置','新用户进入后缺少可用信息','种子用户供给、固定栏目、主题活动和精选内容'),
    ('功能过多导致入口难懂','使用成本上升','首页只保留高频入口，古风名下统一展示现代副标题'),
    ('隐私泄露','手机号、班级和位置被滥用','默认最小化展示，私聊授权和敏感信息脱敏，后台操作留痕'),
], widths=[3.1,5.4,6.7], font_size=8.7)

doc.add_heading('十一、附录', level=1)
doc.add_heading('附录 A 入口命名对照表', level=2)
table(doc, ['古风名称','现代名称','一句话说明'], [
    ('找东家','求职招聘','找实习、兼职、校招和职业机会'),('镖局','校园跑腿','发布和承接校园互助任务'),('茶话会','校园讨论','聊校园、问问题、看动态'),('悬赏令','悬赏任务','有明确报酬的任务与需求'),('互换人生','交换体验','用技能、物品或体验换取需要的资源'),('瓦市','啤酒吃饭','约饭、餐饮优惠和商家活动'),('拼一刀','团购拼单','多人报名完成团购'),('找搭子','兴趣匹配','寻找学习、运动和活动伙伴'),('典当行','二手闲置','发布、浏览和交换闲置物品'),('龙虎榜','通讯录','查找同学、组织和公开联系方式'),('异次元入口','二次元与装扮','头像、装扮和兴趣身份玩法'),('邸报','校园资讯','院内通知、活动和精选信息'),('掌柜信箱','意见反馈','建议、申诉和问题反馈'),
], widths=[3.1,4.0,8.1], font_size=8.8)
doc.add_heading('附录 B V1.0 功能清单', level=2)
for x in ['微信登录与学院身份认证；','首页入口、邸报和公告；','找东家岗位发布、浏览、收藏和联系；','茶话会发帖、评论、点赞、收藏、举报；','找搭子发布、筛选、报名和私聊；','典当行二手发布、搜索、收藏和联系；','镖局任务发布、接单、状态变更和评价；','龙虎榜用户与组织公开信息展示；','掌柜信箱意见提交；','管理员用户、内容、举报和运营配置后台。']:
    bullet(doc, x)
doc.add_heading('附录 C 产品原则', level=2)
for x in ['古风表达服务于功能理解，所有入口同时显示现代功能名。','先做商学院内部可用的真实闭环，再扩展到全校和更多商业能力。','用户身份可信、内容可管理、线下风险有提示。','每个高频场景都要有明确的发布、响应、完成和反馈状态。']:
    bullet(doc, x)

footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = footer.add_run('校园搭子商学院复古社群小程序 PRD  |  V1.0')
fr.font.name='Microsoft YaHei'; fr._element.rPr.rFonts.set(qn('w:eastAsia'),'Microsoft YaHei'); fr.font.size=Pt(8); fr.font.color.rgb=RGBColor(120,120,120)

doc.save(OUT)
print(OUT)
