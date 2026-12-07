# Maintainer: mahziyarng98 <https://github.com/mahziyarng98>
pkgname=cline-desktop-persian-bin
pkgver=0.0.51
pkgrel=1
pkgdesc='Cline desktop with an application-scoped Persian font fallback'
arch=('x86_64')
url='https://github.com/mahziyarng98/cline-arch-persian'
# Upstream Cline is Apache-2.0; companion packaging is MIT.
license=('Apache-2.0' 'MIT')
depends=('gtk3' 'libayatana-appindicator' 'webkit2gtk-4.1' 'fontconfig' 'vazirmatn-fonts')
provides=("cline=$pkgver" 'cline-desktop')
conflicts=('cline' 'cline-desktop' 'cline-desktop-bin')
options=('!strip' '!debug')
source=("https://github.com/cline/cline/releases/download/desktop-v${pkgver}/Cline_${pkgver}_amd64.deb"
        'fonts.conf' 'cline-persian' 'Cline.desktop' 'LICENSE')
noextract=("Cline_${pkgver}_amd64.deb")
sha256sums=(
  'f7d9e7043a6d87db491922475edc88ccdc15ecf19c8a65e990abcd40885629da'
  '14afa6d24e41217589362fdd215d588e877b2a1f05f30b55427d18bfd2fac97f'
  'a5f5954fdf747dcd7e0acf8245b138165775ec9ce8ab3050f0771a0c0660d684'
  '5c7b10116a06671cd5df387a4a3b7be2cf099cdb9833142c946b8f88781bf5ab'
  '10ed667d124dba2db271ae7ad7875b047733e5b6ed32508efebdd24459cc726e'
)

package() {
  # Keep upstream ELF files and their appended Bun payloads byte-for-byte.
  bsdtar -xOf "$srcdir/Cline_${pkgver}_amd64.deb" data.tar.gz | bsdtar -xf - -C "$pkgdir"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/fonts.conf" "$pkgdir/usr/share/cline-persian/fonts.conf"
  install -Dm755 "$srcdir/cline-persian" "$pkgdir/usr/bin/cline-persian"
  install -Dm644 "$srcdir/Cline.desktop" "$pkgdir/usr/share/applications/Cline.desktop"
}
