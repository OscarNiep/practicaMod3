FROM postgres:latest

# Configurar locales UTF-8
RUN apt-get update && apt-get install -y locales
RUN sed -i '/es_MX.UTF-8/s/^# //g' /etc/locale.gen && locale-gen
ENV LANG es_MX.UTF-8
ENV LC_ALL es_MX.UTF-8

# Copiar scripts SQL
COPY init.sql /docker-entrypoint-initdb.d/
COPY save_data.sql /docker-entrypoint-initdb.d/

# Dar permisos correctos
RUN chmod 644 /docker-entrypoint-initdb.d/*