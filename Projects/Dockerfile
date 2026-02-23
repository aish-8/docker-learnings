# creating a base image

FROM eclipse-temurin:17-jdk


#creating a working directory

WORKDIR /app


# copy source code to working directory

COPY . .

#compile and execute

RUN javac Main.java 
 
EXPOSE 3001

#exceute the container9run the java application when the container starts)

CMD ["java", "Main" ]
