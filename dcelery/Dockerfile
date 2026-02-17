# Alpine Linux based Django Dockerfile
FROM python:3.12-alpine

# Set the working directory in the container
WORKDIR /usr/src/app

# prevent python creating .pyc files
ENV PYTHONDONTWRITEBYTECODE 1

# install pip
RUN pip install --upgrade pip

# copy the requirements file into the container
COPY ./requirements.txt /usr/src/app/requirements.txt
# install the requirements
RUN pip install -r requirements.txt

# copy the entrypoint script into the container
COPY ./entrypoint.sh /usr/src/app/entrypoint.sh

# make the entrypoint script executable
RUN chmod +x /usr/src/app/entrypoint.sh

# copy the rest of the application code into the container
COPY . /usr/src/app

# set the entrypoint to the entrypoint script
ENTRYPOINT ["/usr/src/app/entrypoint.sh"]



