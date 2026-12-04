FROM node:alpine

WORKDIR /app

COPY package.json ./
RUN npm install

COPY index.html ./
COPY server.js ./

EXPOSE 8000

CMD ["node", "server.js"]
