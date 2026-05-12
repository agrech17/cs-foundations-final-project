

if __name__ == '__main__':
    print('welcome to study buddy, science edition!')

    questions = [
        'what is the largest organ of the human body?',
        'what is the fastest animal on earth?',
        ''
    ]

    hints = [
        'it\'s important to use sunscreen!',
        'this animal flies ...'
    ]

    answers = [
        'skin',
        'hawk'
    ]

    i = 0
    while i < len(questions):
        response = input(questions[i] + ' ')

        if response.lower() != answers[i]:
            response = input(hints[i] + ' ')

            if response.lower() == questions[i]:
                print('correct!')
            else:
                print('incorrect ...')
        else:
            print('correct!')
        
        i += 1