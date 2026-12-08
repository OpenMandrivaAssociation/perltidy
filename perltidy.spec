Summary:	Script which indents and reformats Perl script
Name:		perltidy
Version:	20260826
Release:	1
License:	GPLv2
Group:		Text tools
Url:		https://perltidy.sourceforge.net/
# SourceForge release archive. A /download link would be stored under the
# name "download", so the lookaside file keeps the upstream archive name.
# https://sourceforge.net/projects/perltidy/files/perltidy/Perl-Tidy-20260826.tar.gz
Source0:	Perl-Tidy-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	make
BuildRequires:	perl-devel

%description
Perltidy is a Perl script which indents and reformats Perl scripts to
make them easier to read. If you write Perl scripts, or spend much time
reading them, you will probably find it useful.

%prep
%setup -q -n Perl-Tidy-%{version}

%build
%__perl Makefile.PL INSTALLDIRS=vendor
%make

%install
%makeinstall_std

%files
%doc README.md COPYING docs
%{_bindir}/*
%{perl_vendorlib}/Perl
%{_mandir}/man1/*
%{_mandir}/man3/*

