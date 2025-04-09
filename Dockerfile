FROM python:3.11.7
LABEL authors="moi"


#RUN apt-get update && apt-get -y install vim jq curl sshpass && pip3 install --upgrade pip
RUN apt-get update && apt-get -y install vim jq curl sshpass

ENV APP /usr/app
RUN mkdir $APP
RUN chmod 0774 $APP
WORKDIR $APP
COPY requirements.txt $APP

RUN python3.11 -m venv venv-3.11
RUN . ./venv-3.11/bin/activate && pip install --no-cache-dir -r requirements.txt

COPY summarization-svc.py $APP/
COPY start.sh  $APP/
COPY setenv.sh $APP/
RUN chmod 755 start.sh 

EXPOSE 8090
CMD ["./start.sh"]