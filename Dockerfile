FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    g++ make cmake pkg-config libpqxx-dev ca-certificates \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /project
COPY CMakeLists.txt ./
COPY include include
COPY src src
RUN cmake -S . -B build && cmake --build build --parallel 2
ENTRYPOINT ["/project/build/sis"]
CMD ["--help"]
