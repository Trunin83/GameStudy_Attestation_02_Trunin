"""Local, teacher-controlled recovery panel. Never calls a remote model."""
import json
from .local_recovery import (
    list_recoverable, load_run, profile_from_saved, known_codes, competency_issues,
    repair_profile_links, topic_issues, add_confirmed_topic_links,
    save_profile_recovery, save_gdp_recovery, preview_gdp,
)
from .diagnostics import operation


def recovery_panel(root, show_plan):
    import streamlit as st
    st.header('Локальное восстановление сохранённых ответов')
    st.caption('Новых запросов DeepSeek нет. Исходные ответы, расходы и параметры экспериментов сохраняются. Результат требует экспертной проверки.')
    previous = st.session_state.get('local_recovery_result')
    if previous:
        plan, cost, directory, profile = previous
        st.success(f'Сохранён восстановленный GDP: {directory.name[:12]} · новых API-запросов: 0')
        st.caption('Историческая расчётная стоимость исходного запроса: '+str(cost.get('estimated_cost_rub', 'неизвестно'))+' ₽')
        show_plan(plan, profile)
        if st.button('Скрыть предыдущий результат восстановления'):
            st.session_state.pop('local_recovery_result', None)
            st.rerun()
    kind = st.radio('Тип сохранённого ответа', ['dip','gdp'], format_func={'dip':'Профиль РПД (DIP)', 'gdp':'Концепция геймификации (GDP)'}.get, key='recovery_kind')
    runs = list_recoverable(root, kind)
    if not runs:
        st.info('Нет незавершённых экспериментов с сохранёнными запросом, ответом и стоимостью. Для сетевой ошибки без ответа локальное восстановление невозможно.')
        return
    names = {r[0]: r[1] for r in runs}
    rid = st.selectbox('Эксперимент', list(names), format_func=lambda r: names[r]+' · '+r[:12], key='recovery_run_'+kind)
    try:
        d, request, data, raw, cost = load_run(root, kind, rid)
        if kind == 'dip':
            _profile_panel(st, root, d, data, raw, cost)
        else:
            _gdp_panel(st, root, d, request, data, raw, cost, show_plan)
    except Exception as exc:
        st.error(f'Локальное восстановление не завершено: {exc}')


def _profile_panel(st, root, d, data, raw, cost):
    rid = d.name
    profile = profile_from_saved(data, raw)
    st.write(profile['title'])
    st.caption('Историческая расчётная стоимость: '+str(cost.get('estimated_cost_rub','неизвестно'))+' ₽')
    issues = competency_issues(profile)
    st.dataframe(issues, use_container_width=True)
    st.write('Извлечённые компетенции и индикаторы:')
    st.dataframe(profile['competencies'], use_container_width=True)
    st.dataframe(profile['topics'], use_container_width=True)
    with st.expander('Исходный текст РПД для локальной сверки'):
        st.text(data.get('document_text',''))
    mode = st.radio('Способ исправления', ['links','json'], format_func={'links':'Уточнить неизвестные ссылки', 'json':'Редактировать профиль по исходной РПД'}.get, key='dip_recovery_mode_'+rid)
    decisions = {}
    complete = True
    if mode == 'links':
        codes = known_codes(profile)
        labels = ['Не выбрано', 'Исключить неподтверждённую связь'] + ['Код: '+c for c in codes]
        for i, issue in enumerate(issues):
            st.write(issue['topic_id']+' — '+issue['code'])
            if issue['format_match']:
                st.caption('Однозначный кандидат при нормализации формата: '+issue['format_match'])
            choice = st.selectbox('Решение', range(len(labels)), format_func=lambda n: labels[n], key=f'dip_recovery_code_{rid}_{i}')
            if choice == 0:
                complete = False
            else:
                decisions[(issue['topic_id'], issue['code'])] = None if choice == 1 else codes[choice-2]
        if not issues:
            st.info('Неизвестных кодов не обнаружено. При другой ошибке используйте редактирование JSON.')
    else:
        edited = st.text_area('Профиль (JSON)', json.dumps(profile, ensure_ascii=False, indent=2), height=440, key='dip_recovery_json_'+rid)
    approved = st.checkbox('Сверил изменения с исходной РПД. Неподтверждённые исключённые связи не будут участвовать в расчётах.', key='dip_recovery_confirm_'+rid+'_'+mode)
    if st.button('Проверить и сохранить профиль (без API)', disabled=not (complete and approved), key='dip_recovery_save_'+rid):
        with operation(root, 'dip_manual_recovery') as op:
            op.bind(d)
            if mode == 'links':
                candidate, log = repair_profile_links(profile, decisions)
            else:
                candidate, log = json.loads(edited), [{'action':'MANUAL_JSON_EDIT_AFTER_SOURCE_REVIEW'}]
            recovered, cost, _ = save_profile_recovery(root, rid, candidate, log, approved=True)
            op.finish('MANUAL_RECOVERY', validation='PASS', new_api_requests=0, human_review_required=True, corrections=len(log))
        st.success('Профиль сохранён. Перейдите в «Проектирование», загрузите тот же файл РПД и выберите сохранённый профиль бесплатно.')
        st.dataframe(recovered['topics'], use_container_width=True)


def _gdp_panel(st, root, d, request, data, raw, cost, show_plan):
    rid = d.name
    payload = data['research_data']
    profile = payload['discipline_profile']
    st.write(raw['concept_name'], profile['title'])
    st.caption('Историческая расчётная стоимость: '+str(cost.get('estimated_cost_rub','неизвестно'))+' ₽')
    info = topic_issues(raw, payload)
    st.json(info)
    st.write('Темы исходной РПД:')
    st.dataframe(profile['topics'], use_container_width=True)
    st.write('Сохранённые механики и правила:')
    st.dataframe([{'ID':m['mechanic_id'],'Название':m['name'],'Темы':', '.join(m['topic_ids']),'Описание':m['description'],'Цель':m['educational_goal'],'Правила':'\n'.join(m['rules'])} for m in raw['mechanics']], use_container_width=True)
    mode = st.radio('Способ исправления', ['links','json'], format_func={'links':'Добавить подтверждённые связи тем и механик', 'json':'Содержательно уточнить концепцию (JSON)'}.get, key='gdp_recovery_mode_'+rid)
    complete = True
    choices = {}
    if mode == 'links':
        complete = not any(info[k] for k in ('unknown_mechanic_topics','unknown_integration_topics','duplicate_integration_topics'))
        if not complete:
            st.warning('Неизвестные/повторяющиеся ID необходимо исправить в режиме JSON.')
        wanted = set(info['integration_without_mechanics']) | set(info['mechanics_without_integration'])
        if info['coverage_required']:
            wanted.update(info['uncovered_rpd_topics'])
        topics = {t['topic_id']:t for t in profile['topics']}
        integration = {t['topic_id']:t for t in raw['topic_integration']}
        mechanics = {m['mechanic_id']:m for m in raw['mechanics']}
        if not wanted:
            st.info('Недостающих связей нет; доступна локальная сборка/проверка сохранённого ответа. Другие нарушения исправляются через JSON.')
        for tid in sorted(wanted):
            t = topics.get(tid, {})
            st.subheader(tid+' — '+t.get('title','Тема не найдена'))
            st.write(t.get('content_summary',''))
            mids = st.multiselect('Подходящие механики (по содержанию)', list(mechanics), default=[m for m,v in mechanics.items() if tid in v['topic_ids']], format_func=lambda m: m+' — '+mechanics[m]['name'], key=f'gdp_recovery_mechanics_{rid}_{tid}')
            application = st.text_area('Как механики применяются к этой теме', integration.get(tid,{}).get('educational_application',''), key=f'gdp_recovery_app_{rid}_{tid}')
            choices[tid] = {'mechanic_ids':mids,'educational_application':application}
            complete = complete and bool(mids) and bool(application.strip())
        st.info('Если ни одна существующая механика не подходит, не добавляйте формальную ссылку. Перейдите в режим JSON и содержательно дополните механику или создайте новую в пределах разрешённой схемы и пула GST.')
    else:
        with st.expander('Допустимые игровые сущности и настройки исходного запроса'):
            st.json(payload['teacher_configuration'])
            st.json([{'ID':c['entity_id'], 'Карточка':c.get('operational_card',{})} for c in payload['game_entity_candidates']])
        edited = st.text_area('Творческий ответ (JSON)', json.dumps(raw, ensure_ascii=False, indent=2), height=520, key='gdp_recovery_json_'+rid)
    approved = st.checkbox('Проверил образовательный смысл изменений, соответствие механик темам и ограничениям преподавателя. Разрешаю локальную сборку и сохранение черновика.', key='gdp_recovery_confirm_'+rid+'_'+mode)
    if st.button('Проверить и сохранить GDP (без API)', disabled=not (complete and approved), key='gdp_recovery_save_'+rid):
        with operation(root, 'gdp_manual_recovery') as op:
            op.bind(d)
            if mode == 'links':
                candidate, log = add_confirmed_topic_links(raw, payload, choices)
            else:
                candidate, log = json.loads(edited), [{'action':'MANUAL_JSON_EDIT_AFTER_CONTENT_REVIEW'}]
            plan, _, _ = save_gdp_recovery(root, rid, candidate, log, approved=True)
            op.finish('MANUAL_RECOVERY', validation='PASS', new_api_requests=0, human_review_required=True, corrections=len(log))
        st.session_state.local_recovery_result = (plan, cost, d, profile)
        st.rerun()
