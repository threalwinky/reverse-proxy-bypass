FROM tomcat:latest

RUN cp -R webapps.dist/* webapps/

COPY conf/tomcat-users.xml conf/tomcat-users.xml
COPY conf/context.xml /usr/local/tomcat/webapps/manager/META-INF/context.xml

CMD ["catalina.sh", "run"]