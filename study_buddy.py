

if __name__ == '__main__':
    print('welcome to study buddy, science edition!')

    questions = [
        'what is the largest organ of the human body?',
        'what is the fastest animal on earth?',
        'how many bones are in the adult human body?',
        'what force pulls objects toward the center of the earth?',
        'what are the only mammals capable of true flight?',
        'what is the center of an atom called?',
        'what organ pumps blood through the human body?'
        'what do you call animals that only eat plants?',
        'what force slows down a rolling soccer ball?',
        'what type of energy is stored in a battery?',
        
    ]

    hints = [
        'it\'s important to use sunscreen!',
        'this animal flies ...',
        '2_6',
        'down',
        'cave',
        'core',
        'salad',
        'rub',
        'battery',

    ]

    answers = [
        'skin',
        'hawk',
        '206',
        'axis'
        'gravity',
        'bats',
        'nucleus',
        'heart',
        'herbivores',
        'friction',
        'chemical',

'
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