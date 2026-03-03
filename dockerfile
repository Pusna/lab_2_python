FROM python:3.11-slim

WORKDIR /pushnia

RUN pip install googletrans==3.1.0a0

ADD . .

CMD [ "python", "lab_2.py" ]