FROM ubuntu:22.04 AS build
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    g++ make cmake pkg-config libpqxx-dev ca-certificates \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY CMakeLists.txt ./
COPY include include
COPY src src
COPY tests/unit.cpp tests/unit.cpp
RUN cmake -S . -B out -DCMAKE_BUILD_TYPE=Release \
    && cmake --build out --parallel 2 \
    && ctest --test-dir out --output-on-failure

FROM ubuntu:22.04 AS runtime
ENV DEBIAN_FRONTEND=noninteractive PGCONNECT_TIMEOUT=5
RUN apt-get update && apt-get install -y --no-install-recommends libpqxx-6.4 ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --uid 10001 --create-home sis
COPY --from=build /build/out/sis /usr/local/bin/sis
USER sis
WORKDIR /home/sis
ENTRYPOINT ["sis"]
CMD ["help"]
