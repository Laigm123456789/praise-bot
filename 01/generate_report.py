from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

doc = Document()

# ---- 样式设置 ----
style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

def add_paragraph(text, bold=False, font_size=11, alignment=None, font_name='宋体'):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.size = Pt(font_size)
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.bold = bold
    if alignment is not None:
        p.alignment = alignment
    return p

def add_sql(sql_text):
    """添加SQL代码"""
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Cm(1)
    run = p.add_run(sql_text)
    run.font.size = Pt(10.5)
    run.font.name = 'Consolas'
    return p

# ========================
# 标题
# ========================
add_paragraph('实 验 报 告', bold=True, font_size=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)

# 基本信息表格
table = doc.add_table(rows=2, cols=8)
table.style = 'Table Grid'

cells_data = [
    ['课程名称', 'SQL Server数据库基础', '实验名称', '数据更新', '', '', '', ''],
    ['学院', '经济贸易学院', '专业班级', '23级数字经济1班', '指导教师', '邹丽新', '学号\n姓名\n实验日期', '163170828***1\n某某某\n2025年12月11日']
]

for i, row_data in enumerate(cells_data):
    for j, text in enumerate(row_data):
        table.cell(i, j).text = text
        for paragraph in table.cell(i, j).paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(9)
                run.font.name = '宋体'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

add_paragraph('')

# ========================
# 一、实验目的
# ========================
add_paragraph('一、实验目的', bold=True)
add_paragraph('1. 了解数据更新的含义。')
add_paragraph('2. 掌握数据更新的方法。')

# ========================
# 二、实验环境
# ========================
add_paragraph('二、实验环境', bold=True)
add_paragraph('1. 硬件环境：微机。')
add_paragraph('2. 软件环境：Windows，Sql server，MySQL Workbench / MySQL Command Line Client')

# ========================
# 三、实验内容
# ========================
add_paragraph('三、实验内容', bold=True)
add_paragraph('题目：根据要求编写SQL语句，并对运行结果截图。（数据插入的第3题15分，其余每小题7分，共85分）')

# ----- 第一题 数据插入 -----
add_paragraph('第一题  数据插入', bold=True, font_size=12)

add_paragraph('1. 用T-SQL命令向医生表插入如下记录。（要求：用不指定列名的方式插入数据。）')
add_paragraph('   医生编号：docjzk013 | 医生姓：李 | 医生名：光民 | 科室：NULL | 电话：默认值')
add_paragraph('【解】', bold=True)
add_sql("INSERT INTO 医生表 VALUES ('docjzk013', '李', '光民', NULL, DEFAULT);")
add_paragraph('')

add_paragraph('2. 用T-SQL命令向医生表插入如下记录。（要求：用指定列名的方式插入数据。）')
add_paragraph('   医生编号：docjzk014 | 医生姓：黄 | 医生名：洪山 | 科室：急诊科 | 电话：NULL')
add_paragraph('【解】', bold=True)
add_sql("INSERT INTO 医生表(医生编号, 医生姓, 医生名, 科室, 电话)")
add_sql("VALUES ('docjzk014', '黄', '洪山', '急诊科', NULL);")
add_paragraph('')

add_paragraph('3. 将医生表中的所有内科医生的资料插入到新的一张表（医生备份表）中。（要求：用两种方法实现）')
add_paragraph('【解】', bold=True)
add_paragraph('方法一（INSERT INTO … SELECT）：')
add_sql("INSERT INTO 医生备份表")
add_sql("SELECT * FROM 医生表 WHERE 科室 = '内科';")
add_paragraph('')
add_paragraph('方法二（SELECT … INTO）：')
add_sql("SELECT * INTO 医生备份表")
add_sql("FROM 医生表")
add_sql("WHERE 科室 = '内科';")
add_paragraph('')

# ----- 第二题 数据修改 -----
add_paragraph('第二题  数据修改', bold=True, font_size=12)

add_paragraph('1. 将上面新插入的医生编号为docjzk013的科室改成内科。')
add_paragraph('【解】', bold=True)
add_sql("UPDATE 医生表 SET 科室 = '内科'")
add_sql("WHERE 医生编号 = 'docjzk013';")
add_paragraph('')

add_paragraph('2. 将病历表中医生编号为docnk003的医生看过的病人的结算金额上浮15%。')
add_paragraph('【解】', bold=True)
add_sql("UPDATE 病历表")
add_sql("SET 结算金额 = 结算金额 * 1.15")
add_sql("WHERE 医生编号 = 'docnk003';")
add_paragraph('')

add_paragraph('3. 将病历表中的病床号字段的值统一加1。')
add_paragraph('【解】', bold=True)
add_sql("UPDATE 病历表 SET 病床号 = 病床号 + 1;")
add_paragraph('')

add_paragraph('4. 将内科的病人的病床号加100。')
add_paragraph('【解】', bold=True)
add_sql("-- 方法一：使用子查询")
add_sql("UPDATE 病历表")
add_sql("SET 病床号 = 病床号 + 100")
add_sql("WHERE 医生编号 IN (SELECT 医生编号 FROM 医生表 WHERE 科室 = '内科');")
add_paragraph('')
add_sql("-- 方法二：使用多表连接（SQL Server语法）")
add_sql("UPDATE 病历表")
add_sql("SET 病床号 = 病床号 + 100")
add_sql("FROM 病历表 a JOIN 医生表 b ON a.医生编号 = b.医生编号")
add_sql("WHERE b.科室 = '内科';")
add_paragraph('')

# ----- 第三题 数据删除 -----
add_paragraph('第三题  数据删除', bold=True, font_size=12)

add_paragraph('1. 将科室为NULL的医生资料删除。')
add_paragraph('【解】', bold=True)
add_sql("DELETE FROM 医生表 WHERE 科室 IS NULL;")
add_paragraph('')

add_paragraph('2. 将科室为心血科且医生编号靠前2位的两位医生资料删除。')
add_paragraph('【解】', bold=True)
add_sql("DELETE FROM 医生表")
add_sql("WHERE 医生编号 IN (")
add_sql("    SELECT TOP 2 医生编号")
add_sql("    FROM 医生表")
add_sql("    WHERE 科室 = '心血科'")
add_sql("    ORDER BY 医生编号")
add_sql(");")
add_paragraph('')

add_paragraph('3. 使用DELETE语句将病历表中的所有数据全部删除。')
add_paragraph('【解】', bold=True)
add_sql("DELETE FROM 病历表;")
add_paragraph('')

add_paragraph('4. 使用TRUNCATE TABLE语句删除医生备份表中的所有信息。')
add_paragraph('【解】', bold=True)
add_sql("TRUNCATE TABLE 医生备份表;")
add_paragraph('')

# ========================
# 四、思考题
# ========================
add_paragraph('四、思考题（每小题5分，共15分）', bold=True)

add_paragraph('1. TRUNCATE TABLE语句的作用是什么？所执行的操作是否可以回滚？', bold=True)
add_paragraph('【答】')
add_paragraph('TRUNCATE TABLE语句的作用是快速删除表中的所有数据行。其特点如下：')
add_paragraph('（1）TRUNCATE TABLE属于DDL（数据定义语言）语句，DELETE属于DML（数据操纵语言）语句。')
add_paragraph('（2）TRUNCATE TABLE不逐行记录删除日志，只记录数据页的释放，因此执行速度比DELETE快得多，特别是对于大数据量的表。')
add_paragraph('（3）TRUNCATE TABLE会重置IDENTITY种子值（自增列从初始值重新开始计数），而DELETE不会。')
add_paragraph('（4）关于回滚：TRUNCATE TABLE是DDL语句，隐式提交事务，执行后无法通过ROLLBACK回滚。但在SQL Server中，如果显式地在BEGIN TRANSACTION...ROLLBACK事务块中使用TRUNCATE TABLE，是可以回滚的。不过从数据库设计规范角度来说，一般不要依赖此特性，应默认TRUNCATE TABLE不可回滚。')
add_paragraph('')

add_paragraph('2. 对于病历表，分别执行DELETE 病历表和DROP TABLE 病历表，结果有什么不同？', bold=True)
add_paragraph('【答】')
add_paragraph('两者有本质区别：')
add_paragraph('（1）DELETE 病历表：仅删除病历表中的所有数据行，但表结构、字段定义、索引、约束、触发器等数据库对象仍然保留。该表依然存在，可以继续向其中插入新数据。DELETE属于DML操作，可以回滚。')
add_paragraph('（2）DROP TABLE 病历表：将整个病历表从数据库中彻底删除，包括表结构、所有数据、索引、约束、触发器等全部被删除。表不再存在于数据库中。DROP属于DDL操作，执行后不可回滚。')
add_paragraph('')

add_paragraph('3. 在插入数据时，INSERT语句中的INTO子句中只出现了部分属性列，则新记录在没有出现的属性列上将取什么值？请结合属性列的不同定义情况进行分析。', bold=True)
add_paragraph('【答】')
add_paragraph('当INSERT语句中只指定了部分列时，未指定的列将根据其定义取不同的值：')
add_paragraph('（1）若该列定义了默认值（DEFAULT约束）：取定义的默认值。')
add_paragraph('（2）若该列允许NULL值（未定义NOT NULL约束），且没有默认值：取NULL。')
add_paragraph('（3）若该列有IDENTITY（自增列）属性：系统自动生成递增的数值。')
add_paragraph('（4）若该列是计算列（computed column）：系统根据表达式自动计算。')
add_paragraph('（5）若该列既不能为NULL（有NOT NULL约束），又没有默认值，也没有IDENTITY属性：INSERT操作将失败，系统报错，提示不能向该列插入NULL值。')
add_paragraph('')

# ========================
# 保存文件
# ========================
output_path = r'c:\Users\21677\Desktop\实验4-数据更新-已完成.docx'
doc.save(output_path)
print(f'文件已保存到: {output_path}')
