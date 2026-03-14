from django.shortcuts import render


def index(request):
    return render(request, 'main/index.html')


def about(request):
    return render(request, 'main/about.html')


def media_world(request):
    return render(request, 'main/media_world.html')


def hse(request):
    return render(request, 'main/hse.html')


def task8(request):
    context = {}
    if request.method == 'POST':
        records_str = request.POST.get('records', '').strip()
        day = request.POST.get('day', '').strip().lower()
        context['records_input'] = request.POST.get('records', '')
        context['day_input'] = request.POST.get('day', '')
        if records_str and day:
            count = 0
            total_hours = 0
            entries = records_str.split('|')
            for entry in entries:
                parts = entry.strip().split(',')
                if len(parts) == 3:
                    _, rec_day, hours_str = parts
                    if rec_day.strip().lower() == day:
                        try:
                            count += 1
                            total_hours += int(hours_str.strip())
                        except ValueError:
                            pass
            context['result_count'] = count
            context['result_hours'] = total_hours
            context['calculated'] = True
    return render(request, 'main/task8.html', context)


def program(request):
    student = {
        'name': 'Шипова Ксения Анатольевна',
        'email': 'kashipova@edu.hse.ru',
        'phone': '+7 965 123 7398',
        'photo': 'task9_images/Шипова Ксения Анатольевна.jpg',
    }

    programme = {
        'name': 'Медиакоммуникации',
        'description': (
            'Институт медиа НИУ ВШЭ первым в России запустил программу бакалавриата по стандарту '
            '«Медиакоммуникации». От других вузов и школ, которые реализуют данное направление, '
            'нас отличает наш опыт — Институт медиа с 2015 года осуществляет успешную подготовку '
            'специалистов в сфере медиакоммуникаций. Об этом свидетельствует высокий спрос среди '
            'работодателей на выпускников Института медиа. В разработке учебного плана принимают '
            'участие признанные лидеры медиаиндустрии, которые входят в Академический совет '
            'программы «Медиакоммуникации».'
        ),
        'description2': (
            'Сегодня медиа — это не только печатная пресса, фотография, кино, радио, телевидение, '
            'но и мобильные приложения, компьютерные игры, электронные книги, технологии '
            'виртуальной и дополненной реальности, социальные сети и многое другое. '
            'Образовательная программа НИУ ВШЭ «Медиакоммуникации» направлена на обучение '
            'будущих архитекторов медиапространства, универсальных специалистов медиасистем, '
            'владеющих не только творческими и технологическими методами, но и управленческими '
            'навыками.'
        ),
    }

    head = {
        'name': 'Куманева Ирина Петровна',
        'role': 'Руководитель программы',
        'email': 'ikumaneva@hse.ru',
        'photo': 'task9_images/Куманева Ирина Петровна.jpg',
    }

    manager = {
        'name': 'Руднева Дарья Сергеевна',
        'role': 'Менеджер программы',
        'email': 'dsrudneva@hse.ru',
        'photo': 'task9_images/Руднева Дарья Сергеевна.jpg',
    }

    classmates = [
        {
            'name': 'Пономарева Валерия Олеговна',
            'email': 'vaolponomareva@edu.hse.ru',
            'phone': '+7 919 155 1553',
            'photo': 'task9_images/Пономарева Валерия Олеговна.jpg',
        },
        {
            'name': 'Путилова Александра Павловна',
            'email': 'apputilova@edu.hse.ru',
            'phone': '+7 906 067 2191',
            'photo': 'task9_images/Путилова Александра Павловна.jpg',
        },
    ]

    return render(request, 'main/program.html', {
        'student': student,
        'programme': programme,
        'head': head,
        'manager': manager,
        'classmates': classmates,
    })
