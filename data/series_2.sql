TRUNCATE TABLE series RESTART IDENTITY CASCADE;

INSERT INTO series (name, photo, rating, status, review)
VALUES
    ('Игра престолов',
    'https://avatars.mds.yandex.net/get-mpic/11552111/2a0000018ee99ef9ce7c5547e0aa39563c10/orig',
    9,
    'watching',
    'эпично');
