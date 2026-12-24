from chain import main

if __name__ == '__main__':
    text = input()
    res = main(text)

    if res is None:
        print('Не удалось обработать запрос')
    else:
        print(res.final_answer)