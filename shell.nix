{ pkgs ? import <nixpkgs> { } }:

let
  pythonWithOpenCV = pkgs.python3.withPackages (ps: [
    (ps.opencv4.override { enableGtk3 = true; })
    ps.numpy
    ps.pytesseract
    ps.requests
    # другие ваши зависимости
  ]);
in
pkgs.mkShell {
  name = "python-opencv-gui-env";

  buildInputs = with pkgs; [
    python3
    pythonWithOpenCV

    # Графические зависимости
    qt5.full
    gtk3
    libglvnd

    # Системные зависимости
    libGL
    libGLU
    xorg.libX11
    zlib

    # Дополнительные зависимости для изображений
    libpng
    libjpeg
    libtiff

    # Для работы X11
    xorg.libXtst
    xorg.libXext
    xorg.libXrender
  ];

  shellHook = ''
    echo "Python OpenCV environment with GUI support is ready"
    echo "Testing OpenCV GUI support..."
    
    # Проверяем, какие бэкенды доступны в OpenCV
    python -c "import cv2; print('OpenCV GUI backends:', cv2.getBuildInformation())" | grep -i "GUI"
    
    # Настройка переменных окружения
    export QT_QPA_PLATFORM_PLUGIN_PATH="${pkgs.qt5.qtbase.bin}/lib/qt-${pkgs.qt5.qtbase.version}/plugins"
    export LD_LIBRARY_PATH=${pkgs.libGL}/lib:${pkgs.gtk3}/lib:${pkgs.qt5.qtbase}/lib:$LD_LIBRARY_PATH
    
    # Для работы с X11
    export DISPLAY=${if pkgs.stdenv.isLinux then ":0" else ""}
  '';
}
