"""Human-readable GDP export, including legacy 1.0 plans. Does not certify validity."""
import json
from io import BytesIO
from pathlib import Path

LABELS={'profile_id':'ID профиля','schema_version':'Версия схемы','discipline':'Дисциплина','concept_description':'Описание концепции','educational_profile':'Образовательный профиль','goals':'Цели','expected_learning_outcomes':'Ожидаемые результаты обучения','primary_genre_id':'Основной жанр','secondary_genre_ids':'Дополнительные жанры','genre_justification':'Обоснование жанра','setting':'Сеттинг','narrative':'Легенда','player_roles':'Роли','organization':'Организация','depth':'Глубина','competition':'Соревнование','mechanics':'Игровые механики','game_loop':'Игровой цикл','progression':'Прогрессия','topic_integration':'Интеграция тем','required_tools':'Инструменты','implementation_plan':'Внедрение','academic_assessment':'Академическое оценивание','game_assessment':'Игровое оценивание','separate_academic_assessment':'Раздельное оценивание','teacher_workload':'Нагрузка преподавателя','risks':'Риски','evaluation_indicators':'Показатели апробации','game_research_references':'Предварительные свидетельства GIP','research_justification':'Исследовательское обоснование','limitations':'Ограничения','validation_status':'Статус проверки','mechanic_id':'ID механики','name':'Название','design_type':'Тип проектирования','entity_ids':'Сущности Codebook','topic_ids':'Темы РПД','educational_goal':'Образовательная цель','description':'Описание','rules':'Правила','result_conditions':'Условия результата','feedback':'Обратная связь','materials':'Материалы','topic_id':'ID темы','educational_application':'Применение','mechanic_ids':'Механики','app_id':'Steam App ID','game_name':'Игра','entity_id':'ID сущности','evidence_ids':'ID свидетельств','educational_transfer':'Перенос в обучение'}
TOOLS={'paper':'Бумага','cards':'Карточки','board':'Доска','messenger':'Мессенджеры'}
def data(plan): return plan.model_dump(mode='json') if hasattr(plan,'model_dump') else plan
def scalar(v): return 'Да' if v is True else 'Нет' if v is False else str(v)
def blocks(plan, profile=None):
    p=data(plan)
    names={t['topic_id']:t['title'] for t in (profile or {}).get('topics',[]) if t.get('title')} if (profile or {}).get('profile_id')==p.get('profile_id') else {}
    def topic_name(t): return t+' — '+names[t] if t in names else t
    genres={'G01':'Экономический симулятор','G02':'Стратегическая кампания','G03':'Ролевая прогрессия','G04':'Квест и расследование','G05':'Соревновательная лига','G06':'Проектная песочница','G07':'Кооперативная миссия','G08':'Сценарный тренажёр решений'}
    types={'ADAPTATION':'Адаптация','COMBINATION':'Комбинирование','EXPERIMENTAL':'Экспериментальное проектирование'}
    yield ('title',p['concept_name'])
    yield ('p','GameStudy — проектная концепция. Требуется экспертная проверка; педагогическая эффективность не установлена.')
    for key,value in p.items():
        if key=='concept_name': continue
        yield ('h1',LABELS.get(key,key))
        if isinstance(value,list):
            if not value: yield ('p','Нет записей')
            for i,item in enumerate(value,1):
                if isinstance(item,dict):
                    yield ('h2',topic_name(item['topic_id']) if 'topic_id' in item else str(item.get('mechanic_id',i))+' — '+str(item.get('name',item.get('game_name',''))))
                    for k,v in item.items():
                        if k=='topic_ids': v=[topic_name(t) for t in v]
                        if k=='design_type': v=types.get(v,v)
                        if isinstance(v,list):
                            yield ('p',LABELS.get(k,k)+':')
                            for x in v: yield ('bullet',scalar(x))
                        else: yield ('p',LABELS.get(k,k)+': '+scalar(v))
                else: yield ('bullet',TOOLS.get(item,item) if key=='required_tools' else genres.get(item,item) if key=='secondary_genre_ids' else scalar(item))
        else: yield ('p',genres.get(value,value) if key=='primary_genre_id' else scalar(value))
def render_markdown(plan, profile=None):
    prefixes={'title':'# ','h1':'## ','h2':'### ','p':'','bullet':'- '}
    return '\n\n'.join(prefixes[k]+v for k,v in blocks(plan, profile))+'\n'
def render_docx(plan, profile=None):
    from docx import Document
    from docx.shared import Pt
    doc=Document(); doc.styles['Normal'].font.name='Calibri'; doc.styles['Normal'].font.size=Pt(11)
    for k,v in blocks(plan, profile):
        if k=='title': doc.add_heading(v,0)
        elif k in ('h1','h2'): doc.add_heading(v,1 if k=='h1' else 2)
        else: doc.add_paragraph(v,style='List Bullet' if k=='bullet' else None)
    out=BytesIO(); doc.save(out); return out.getvalue()
def export_plan(plan,directory,profile=None):
    d=Path(directory); d.mkdir(parents=True,exist_ok=True)
    files={'json':json.dumps(data(plan),ensure_ascii=False,indent=2,allow_nan=False).encode(),'md':render_markdown(plan,profile).encode(),'docx':render_docx(plan,profile)}
    paths={k:d/f'gamification_plan.{k}' for k in files}
    for k,p in paths.items():
        if p.exists() and p.read_bytes()!=files[k]: raise FileExistsError(f'Export exists: {p}; choose a new directory')
    for k,p in paths.items():
        if not p.exists(): p.write_bytes(files[k])
    return paths
