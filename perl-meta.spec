#
# Conditional build:
%bcond_without	tests	# unit tests
#
%define		pnam	meta
Summary:	meta - meta-programming API
Summary(pl.UTF-8):	meta - API metaprogramowania
Name:		perl-meta
Version:	0.015
Release:	1
# same as perl
License:	GPL v1+ or Artistic
Group:		Development/Languages/Perl
Source0:	https://www.cpan.org/modules/by-authors/id/P/PE/PEVANS/%{pnam}-%{version}.tar.gz
# Source0-md5:	6fa3c7c1a51b3da9610cbf99ea4df3e4
URL:		https://metacpan.org/dist/meta
BuildRequires:	perl-Module-Build
BuildRequires:	perl-devel >= 1:5.8.0
BuildRequires:	rpm-perlprov >= 4.1-13
%if %{with tests}
BuildRequires:	perl-Test2-Suite
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package provides API access to metaprogramming abilities of the
Perl interpreter - inspecting and manipulating packages, symbols and
other internal structures of a running program.

%description -l pl.UTF-8
Ten pakiet udostępnia API do możliwości metaprogramowania interpretera
Perla - badania i modyfikowania pakietów, symboli oraz innych
wewnętrznych struktur działającego programu.

%prep
%setup -q -n %{pnam}-%{version}

%build
%{__perl} Build.PL \
	destdir=$RPM_BUILD_ROOT \
	installdirs=vendor
./Build

%{?with_tests:./Build test}

%install
rm -rf $RPM_BUILD_ROOT

./Build install

%{__rm} $RPM_BUILD_ROOT%{perl_vendorarch}/auto/meta/*.bs
# single-level auto/ dir; global cleanup only catches nested auto/X/Y/.packlist
%{__rm} $RPM_BUILD_ROOT%{perl_vendorarch}/auto/meta/.packlist

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Changes README
%{perl_vendorarch}/meta.pm
%dir %{perl_vendorarch}/auto/meta
%attr(755,root,root) %{perl_vendorarch}/auto/meta/meta.so
%{_mandir}/man3/meta.3pm*
