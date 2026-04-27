%bcond_with tests

Name:           python3-jmespath
Version:        1.0.1
Release:        1%{?dist}
Summary:        JMESPath is a query language for JSON
Summary(ru):    JMESPath — язык запросов для JSON
License:        MIT
URL:            https://pypi.python.org/pypi/jmespath
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://files.pythonhosted.org/packages/00/2a/e867e8531cf3e36b41201936b7fa7ba7b5702dbef42922193f05c8976cd6/jmespath-%{version}.tar.gz

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml

%if %{with tests}
BuildRequires:  curl-devel
BuildRequires:  openssl-devel
BuildRequires:  python3-pytest
%endif

Requires:       python3
Provides:       python%{python3_version}dist(jmespath)

%description
JMESPath is a query language for JSON. This package provides the JMESPath implementation
for Python 3, allowing efficient extraction and transformation of JSON data.

%description -l ru
JMESPath — язык запросов для JSON. Пакет предоставляет реализацию JMESPath для Python 3,
позволяя удобно и эффективно извлекать и преобразовывать данные в формате JSON.

%prep
%autosetup -n jmespath-%{version}

%build
%py3_build

%install
%py3_install

# RU: Переименовываем консольный скрипт под python3 и создаём совместимое имя (как в исходном spec).
# EN: Rename the console script for python3 versioned name (as in the original spec).
if [ -f %{buildroot}%{_bindir}/jp.py ]; then
    mv %{buildroot}%{_bindir}/jp.py %{buildroot}%{_bindir}/jp.py-%{python3_version}
fi

%if %{with tests}
%check
%pytest -q
%endif

%files
%defattr(-,root,root,-)
%{_bindir}/jp.py-%{python3_version}
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
