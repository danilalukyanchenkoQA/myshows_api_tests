TRUNCATE TABLE series RESTART IDENTITY CASCADE;

INSERT INTO series (name, photo, rating, status, review)
VALUES
    ('Во все тяжкие', 'https://basket-05.wbbasket.ru/vol776/part77691/77691501/images/big/1.webp', 10, 'watched', 'тест'),
    ('Игра престолов', 'https://avatars.mds.yandex.net/get-mpic/11552111/2a0000018ee99ef9ce7c5547e0aa39563c10/orig', 9, 'watching', 'эпично'),
    ('Черное зеркало', 'https://cdn1.ozone.ru/s3/multimedia-s/6386270164.jpg', 8, 'watched', 'страшно');
